import requests
import sys
import json
from datetime import datetime

class PortalDoAlunoAPITester:
    def __init__(self, base_url="https://student-hub-367.preview.emergentagent.com"):
        self.base_url = base_url
        self.token = None
        self.tests_run = 0
        self.tests_passed = 0
        self.test_results = []

    def run_test(self, name, method, endpoint, expected_status, data=None, headers=None):
        """Run a single API test"""
        url = f"{self.base_url}/{endpoint}"
        test_headers = {'Content-Type': 'application/json'}
        
        if self.token:
            test_headers['Authorization'] = f'Bearer {self.token}'
        
        if headers:
            test_headers.update(headers)

        self.tests_run += 1
        print(f"\n🔍 Testing {name}...")
        print(f"   URL: {url}")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=test_headers, timeout=10)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=test_headers, timeout=10)
            elif method == 'PUT':
                response = requests.put(url, json=data, headers=test_headers, timeout=10)
            elif method == 'DELETE':
                response = requests.delete(url, headers=test_headers, timeout=10)

            success = response.status_code == expected_status
            
            if success:
                self.tests_passed += 1
                print(f"✅ Passed - Status: {response.status_code}")
                try:
                    response_data = response.json()
                    print(f"   Response: {json.dumps(response_data, indent=2)[:200]}...")
                except:
                    print(f"   Response: {response.text[:100]}...")
            else:
                print(f"❌ Failed - Expected {expected_status}, got {response.status_code}")
                print(f"   Response: {response.text}")

            self.test_results.append({
                "test": name,
                "method": method,
                "endpoint": endpoint,
                "expected_status": expected_status,
                "actual_status": response.status_code,
                "success": success,
                "response": response.text[:500] if not success else "OK"
            })

            return success, response.json() if success and response.content else {}

        except Exception as e:
            print(f"❌ Failed - Error: {str(e)}")
            self.test_results.append({
                "test": name,
                "method": method,
                "endpoint": endpoint,
                "expected_status": expected_status,
                "actual_status": "ERROR",
                "success": False,
                "response": str(e)
            })
            return False, {}

    def test_root_endpoint(self):
        """Test root API endpoint"""
        return self.run_test("Root API", "GET", "api/", 200)

    def test_news_endpoint(self):
        """Test news endpoint (public)"""
        return self.run_test("Get News", "GET", "api/news", 200)

    def test_login(self, username="thales.marques", password="123456"):
        """Test login and get token"""
        success, response = self.run_test(
            "Login",
            "POST",
            "api/auth/login",
            200,
            data={"username": username, "password": password}
        )
        if success and 'access_token' in response:
            self.token = response['access_token']
            print(f"   Token received: {self.token[:20]}...")
            return True, response
        return False, {}

    def test_invalid_login(self):
        """Test login with invalid credentials"""
        return self.run_test(
            "Invalid Login",
            "POST",
            "api/auth/login",
            401,
            data={"username": "invalid", "password": "wrong"}
        )

    def test_get_current_user(self):
        """Test getting current user info"""
        return self.run_test("Get Current User", "GET", "api/auth/me", 200)

    def test_get_enrollment(self):
        """Test getting enrollment data"""
        return self.run_test("Get Enrollment", "GET", "api/enrollment", 200)

    def test_get_schedules(self):
        """Test getting schedules"""
        return self.run_test("Get Schedules", "GET", "api/schedules", 200)

    def test_get_grades(self):
        """Test getting grades"""
        return self.run_test("Get Grades", "GET", "api/grades", 200)

    def test_get_messages(self):
        """Test getting messages"""
        return self.run_test("Get Messages", "GET", "api/messages", 200)

    def test_get_external_links(self):
        """Test getting external links"""
        return self.run_test("Get External Links", "GET", "api/external-links", 200)

    def test_get_processes(self):
        """Test getting processes"""
        return self.run_test("Get Processes", "GET", "api/processes", 200)

    def test_create_process(self):
        """Test creating a new process"""
        return self.run_test(
            "Create Process",
            "POST",
            "api/processes?process_type=Solicitação de Histórico&description=Solicitação de histórico escolar para fins de transferência",
            201
        )

    def test_mark_message_read(self):
        """Test marking message as read"""
        # First get messages to get a valid message ID
        success, messages_response = self.test_get_messages()
        if success and messages_response:
            if isinstance(messages_response, list) and len(messages_response) > 0:
                message_id = messages_response[0].get('id')
                if message_id:
                    return self.run_test(
                        "Mark Message Read",
                        "PUT",
                        f"api/messages/{message_id}/read",
                        200
                    )
        return False, {}

    def test_get_courses(self):
        """Test getting all courses"""
        success, response = self.run_test("Get Courses", "GET", "api/courses", 200)
        if success and isinstance(response, list):
            print(f"   Found {len(response)} courses")
            return success, response
        return False, {}

    def test_get_disciplines(self, course_id=None):
        """Test getting disciplines"""
        endpoint = "api/disciplines"
        if course_id:
            endpoint += f"?course_id={course_id}"
        success, response = self.run_test(f"Get Disciplines{' for ' + course_id if course_id else ''}", "GET", endpoint, 200)
        if success and isinstance(response, list):
            print(f"   Found {len(response)} disciplines")
            return success, response
        return False, {}

    def test_get_discipline_requests(self):
        """Test getting discipline requests"""
        return self.run_test("Get Discipline Requests", "GET", "api/discipline-requests", 200)

    def test_create_discipline_request(self, discipline_id):
        """Test creating a new discipline request"""
        return self.run_test(
            "Create Discipline Request",
            "POST", 
            "api/discipline-requests",
            201,
            data={"discipline_id": discipline_id, "priority": 1}
        )

    def test_delete_discipline_request(self, request_id):
        """Test deleting a discipline request"""
        return self.run_test(
            "Delete Discipline Request",
            "DELETE",
            f"api/discipline-requests/{request_id}",
            200
        )

    def test_protected_endpoints_without_token(self):
        """Test protected endpoints without authentication"""
        old_token = self.token
        self.token = None
        
        endpoints = [
            ("api/auth/me", "Get Current User"),
            ("api/enrollment", "Get Enrollment"),
            ("api/schedules", "Get Schedules"),
            ("api/grades", "Get Grades"),
            ("api/messages", "Get Messages"),
            ("api/external-links", "Get External Links"),
            ("api/processes", "Get Processes"),
            ("api/courses", "Get Courses"),
            ("api/disciplines", "Get Disciplines"),
            ("api/discipline-requests", "Get Discipline Requests")
        ]
        
        failed_auth_count = 0
        for endpoint, name in endpoints:
            success, _ = self.run_test(f"Unauth {name}", "GET", endpoint, 401)
            if success:
                failed_auth_count += 1
        
        self.token = old_token
        return failed_auth_count == len(endpoints)

def main():
    """Main test execution"""
    print("🚀 Starting Portal do Aluno API Tests\n")
    print("=" * 60)
    
    tester = PortalDoAlunoAPITester()
    
    # Test public endpoints
    print("\n📢 Testing Public Endpoints")
    print("-" * 30)
    tester.test_root_endpoint()
    tester.test_news_endpoint()
    
    # Test authentication
    print("\n🔐 Testing Authentication")
    print("-" * 30)
    tester.test_invalid_login()
    
    login_success, login_response = tester.test_login()
    if not login_success:
        print("\n❌ Login failed, stopping protected endpoint tests")
        print("\n📊 Final Results:")
        print(f"Tests passed: {tester.tests_passed}/{tester.tests_run}")
        return 1
    
    # Test user info
    print("\n👤 Testing User Information")
    print("-" * 30)
    tester.test_get_current_user()
    
    # Test academic data endpoints
    print("\n🎓 Testing Academic Data")
    print("-" * 30)
    tester.test_get_enrollment()
    tester.test_get_schedules()
    tester.test_get_grades()
    
    # Test communication endpoints
    print("\n💬 Testing Communication")
    print("-" * 30)
    tester.test_get_messages()
    tester.test_mark_message_read()
    
    # Test utility endpoints
    print("\n🔗 Testing Utility Features")
    print("-" * 30)
    tester.test_get_external_links()
    tester.test_get_processes()
    tester.test_create_process()
    
    # Test new discipline request functionality
    print("\n📚 Testing Discipline Request Features")
    print("-" * 30)
    courses_success, courses = tester.test_get_courses()
    if courses_success and courses:
        print(f"   ✅ Found {len(courses)} courses")
        
        # Test getting disciplines for a specific course
        cc_course = next((c for c in courses if 'Computação' in c.get('name', '')), courses[0] if courses else None)
        if cc_course:
            disciplines_success, disciplines = tester.test_get_disciplines(cc_course['id'])
            if disciplines_success and disciplines:
                print(f"   ✅ Found {len(disciplines)} disciplines for {cc_course['name']}")
                
                # Test discipline request workflow
                tester.test_get_discipline_requests()
                
                # Try to create a discipline request
                if disciplines:
                    first_discipline = disciplines[0]
                    request_success, request_response = tester.test_create_discipline_request(first_discipline['id'])
                    
                    if request_success and 'id' in request_response:
                        print(f"   ✅ Created discipline request for {first_discipline['name']}")
                        
                        # Test deleting the request
                        delete_success, _ = tester.test_delete_discipline_request(request_response['id'])
                        if delete_success:
                            print(f"   ✅ Successfully deleted discipline request")
                        else:
                            print(f"   ⚠️ Failed to delete discipline request")
                    else:
                        print(f"   ⚠️ Failed to create discipline request")
            else:
                print(f"   ❌ Failed to get disciplines for course")
        else:
            print(f"   ⚠️ No Computer Science course found for testing")
    else:
        print(f"   ❌ Failed to get courses")
    
    # Test security
    print("\n🛡️ Testing Security")
    print("-" * 30)
    auth_test_passed = tester.test_protected_endpoints_without_token()
    print(f"Protected endpoints security: {'✅ PASS' if auth_test_passed else '❌ FAIL'}")
    
    # Print final results
    print("\n" + "=" * 60)
    print("📊 Final Test Results")
    print("=" * 60)
    print(f"Tests passed: {tester.tests_passed}/{tester.tests_run}")
    print(f"Success rate: {(tester.tests_passed/tester.tests_run*100):.1f}%")
    
    # Print failed tests
    failed_tests = [test for test in tester.test_results if not test['success']]
    if failed_tests:
        print(f"\n❌ Failed Tests ({len(failed_tests)}):")
        for test in failed_tests:
            print(f"   • {test['test']}: {test['actual_status']} (expected {test['expected_status']})")
    
    # Save detailed results
    with open('/app/backend_test_results.json', 'w') as f:
        json.dump({
            "summary": {
                "total_tests": tester.tests_run,
                "passed_tests": tester.tests_passed,
                "failed_tests": tester.tests_run - tester.tests_passed,
                "success_rate": tester.tests_passed/tester.tests_run*100
            },
            "test_details": tester.test_results
        }, f, indent=2)
    
    return 0 if tester.tests_passed == tester.tests_run else 1

if __name__ == "__main__":
    sys.exit(main())
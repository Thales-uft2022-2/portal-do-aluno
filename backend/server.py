from fastapi import FastAPI, APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional
import uuid
from datetime import datetime, timezone
import jwt
import bcrypt

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# JWT Secret
JWT_SECRET = os.environ.get('JWT_SECRET', 'portal-aluno-secret-key-2024')
security = HTTPBearer()

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# ============== MODELS ==============

class UserLogin(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: str
    username: str
    name: str
    email: str
    course: str
    enrollment_number: str
    avatar_url: Optional[str] = None

class TokenResponse(BaseModel):
    access_token: str
    user: UserResponse

class NewsItem(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    date: str
    link: Optional[str] = None

class Enrollment(BaseModel):
    id: str
    student_name: str
    enrollment_number: str
    course: str
    campus: str
    status: str
    entry_year: str
    semester: str
    period: str

class Schedule(BaseModel):
    id: str
    discipline: str
    professor: str
    day: str
    start_time: str
    end_time: str
    room: str

class Grade(BaseModel):
    id: str
    discipline: str
    av1: Optional[float] = None
    av2: Optional[float] = None
    av3: Optional[float] = None
    final: Optional[float] = None
    status: str
    absences: int

class Message(BaseModel):
    id: str
    title: str
    sender: str
    date: str
    content: str
    read: bool = False

class ExternalLink(BaseModel):
    id: str
    title: str
    url: str
    description: str
    category: str

class Process(BaseModel):
    id: str
    protocol: str
    type: str
    status: str
    created_at: str
    updated_at: str
    description: str

class Course(BaseModel):
    id: str
    name: str
    campus: str
    code: str

class Discipline(BaseModel):
    id: str
    code: str
    name: str
    course_id: str
    credits: int
    workload: int
    professor: str
    schedule_day: str
    schedule_time: str
    room: str
    turma: str
    spots: int
    enrolled: int

class DisciplineRequest(BaseModel):
    id: str
    discipline_id: str
    discipline_name: str
    discipline_code: str
    turma: str
    status: str  # Solicitada, Aceita/Matriculada, Solicitação cancelada
    request_date: str
    priority: int
    user_id: str

class DisciplineRequestCreate(BaseModel):
    discipline_id: str
    priority: int = 1

# ============== SEED DATA ==============

async def seed_database():
    # Check if data already exists
    user_count = await db.users.count_documents({})
    if user_count > 0:
        return

    # Create demo users
    demo_users = [
        {
            "id": str(uuid.uuid4()),
            "username": "thales.marques",
            "password": bcrypt.hashpw("123456".encode(), bcrypt.gensalt()).decode(),
            "name": "Thales Marques Rodrigues",
            "email": "thales.marques@mail.uft.edu.br",
            "course": "Ciência da Computação",
            "campus": "Palmas",
            "enrollment_number": "2021210156",
            "avatar_url": None
        },
        {
            "id": str(uuid.uuid4()),
            "username": "Dihogo.carneiro",
            "password": bcrypt.hashpw("1234".encode(), bcrypt.gensalt()).decode(),
            "name": "Dihogo Carneiro Silva",
            "email": "dihogo.carneiro@mail.uft.edu.br",
            "course": "Ciência da Computação",
            "campus": "Palmas",
            "enrollment_number": "2021210157",
            "avatar_url": None
        },
        {
            "id": str(uuid.uuid4()),
            "username": "iago.arruda",
            "password": bcrypt.hashpw("12345".encode(), bcrypt.gensalt()).decode(),
            "name": "Iago Arruda Santos",
            "email": "iago.arruda@mail.uft.edu.br",
            "course": "Ciência da Computação",
            "campus": "Palmas",
            "enrollment_number": "2021210158",
            "avatar_url": None
        }
    ]
    await db.users.insert_many(demo_users)

    # Seed courses (all university courses)
    courses_data = [
        {"id": "cc-palmas", "name": "Ciência da Computação", "campus": "Palmas", "code": "5CCO"},
        {"id": "adm-mat", "name": "Administração - Matutino", "campus": "Palmas", "code": "5ADM"},
        {"id": "adm-not", "name": "Administração - Noturno", "campus": "Palmas", "code": "5ADN"},
        {"id": "arq-urb", "name": "Arquitetura e Urbanismo", "campus": "Palmas", "code": "5ARQ"},
        {"id": "cont", "name": "Ciências Contábeis", "campus": "Palmas", "code": "5CON"},
        {"id": "eco", "name": "Ciências Econômicas", "campus": "Palmas", "code": "5ECO"},
        {"id": "dir", "name": "Direito", "campus": "Palmas", "code": "5DIR"},
        {"id": "enf", "name": "Enfermagem", "campus": "Palmas", "code": "5ENF"},
        {"id": "eng-amb", "name": "Engenharia Ambiental", "campus": "Palmas", "code": "5EAM"},
        {"id": "eng-civ", "name": "Engenharia Civil", "campus": "Palmas", "code": "5ECV"},
        {"id": "eng-ali", "name": "Engenharia de Alimentos", "campus": "Palmas", "code": "5EAL"},
        {"id": "eng-ele", "name": "Engenharia Elétrica", "campus": "Palmas", "code": "5EEL"},
        {"id": "fil", "name": "Filosofia", "campus": "Palmas", "code": "5FIL"},
        {"id": "jor", "name": "Jornalismo", "campus": "Palmas", "code": "5JOR"},
        {"id": "med", "name": "Medicina", "campus": "Palmas", "code": "5MED"},
        {"id": "nut", "name": "Nutrição", "campus": "Palmas", "code": "5NUT"},
        {"id": "ped", "name": "Pedagogia", "campus": "Palmas", "code": "5PED"},
        {"id": "tea", "name": "Teatro", "campus": "Palmas", "code": "5TEA"},
    ]
    await db.courses.insert_many(courses_data)

    # Seed disciplines for Ciência da Computação
    disciplines_cc = [
        {"id": str(uuid.uuid4()), "code": "5CCO6014", "name": "Estrutura de dados II", "course_id": "cc-palmas", "credits": 4, "workload": 60, "professor": "Prof. Dr. Carlos Silva", "schedule_day": "Quinta-feira", "schedule_time": "14:00-17:40", "room": "Lab 02", "turma": "T. ED-II", "spots": 40, "enrolled": 35},
        {"id": str(uuid.uuid4()), "code": "5CCO6022", "name": "Sistemas digitais", "course_id": "cc-palmas", "credits": 4, "workload": 60, "professor": "Prof. Dr. Pedro Costa", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "room": "Lab 01", "turma": "T. SD", "spots": 40, "enrolled": 38},
        {"id": str(uuid.uuid4()), "code": "5CCO6092", "name": "Inteligência Artificial Generativa", "course_id": "cc-palmas", "credits": 4, "workload": 60, "professor": "Profa. Dra. Ana Lima", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "room": "Sala 302", "turma": "T. IAG-OPT", "spots": 30, "enrolled": 30},
        {"id": str(uuid.uuid4()), "code": "5CCO6023", "name": "Teoria dos grafos", "course_id": "cc-palmas", "credits": 4, "workload": 60, "professor": "Prof. Dr. Lucas Ferreira", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "room": "Sala 201", "turma": "T. TGrafos", "spots": 40, "enrolled": 32},
        {"id": str(uuid.uuid4()), "code": "5CCO6020", "name": "Geometria analítica e álgebra linear", "course_id": "cc-palmas", "credits": 4, "workload": 60, "professor": "Profa. Dra. Maria Santos", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "room": "Sala 105", "turma": "T. GAAL", "spots": 45, "enrolled": 40},
        {"id": str(uuid.uuid4()), "code": "5CCO6028", "name": "Projeto de sistemas", "course_id": "cc-palmas", "credits": 4, "workload": 60, "professor": "Prof. Dr. João Oliveira", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "room": "Lab 03", "turma": "T. PS", "spots": 35, "enrolled": 28},
        {"id": str(uuid.uuid4()), "code": "5CCO6036", "name": "Compiladores", "course_id": "cc-palmas", "credits": 4, "workload": 60, "professor": "Prof. Dr. Lucas Ferreira", "schedule_day": "Quarta-feira", "schedule_time": "14:00-17:40", "room": "Sala 201", "turma": "T. COMP", "spots": 40, "enrolled": 25},
        {"id": str(uuid.uuid4()), "code": "5CCO6024", "name": "Computação gráfica", "course_id": "cc-palmas", "credits": 4, "workload": 60, "professor": "Prof. Dr. Carlos Silva", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "room": "Lab 02", "turma": "T. CG", "spots": 30, "enrolled": 28},
        {"id": str(uuid.uuid4()), "code": "5CCO6025", "name": "Desenvolvimento webmobile", "course_id": "cc-palmas", "credits": 4, "workload": 60, "professor": "Prof. Dr. Pedro Costa", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "room": "Lab 01", "turma": "T. WEB", "spots": 35, "enrolled": 35},
        {"id": str(uuid.uuid4()), "code": "5CCO6030", "name": "Estágio supervisionado", "course_id": "cc-palmas", "credits": 6, "workload": 90, "professor": "Coordenação", "schedule_day": "A definir", "schedule_time": "A definir", "room": "A definir", "turma": "T. EST", "spots": 50, "enrolled": 20},
        {"id": str(uuid.uuid4()), "code": "5CCO6015", "name": "Interface homem-computador", "course_id": "cc-palmas", "credits": 4, "workload": 60, "professor": "Prof. Dr. Carlos Silva", "schedule_day": "Segunda-feira", "schedule_time": "08:00-10:00", "room": "Sala 201", "turma": "T. IHC", "spots": 40, "enrolled": 38},
        {"id": str(uuid.uuid4()), "code": "5CCO6026", "name": "Linguagens formais e autômatos", "course_id": "cc-palmas", "credits": 4, "workload": 60, "professor": "Prof. Dr. Lucas Ferreira", "schedule_day": "Sexta-feira", "schedule_time": "14:00-17:40", "room": "Sala 302", "turma": "T. LFA", "spots": 40, "enrolled": 30},
        {"id": str(uuid.uuid4()), "code": "5CCO6008", "name": "Metodologia científica", "course_id": "cc-palmas", "credits": 2, "workload": 30, "professor": "Profa. Dra. Maria Santos", "schedule_day": "Quarta-feira", "schedule_time": "10:00-12:00", "room": "Sala 105", "turma": "T. MC", "spots": 50, "enrolled": 45},
        {"id": str(uuid.uuid4()), "code": "5CCO6077", "name": "Mineração de dados", "course_id": "cc-palmas", "credits": 4, "workload": 60, "professor": "Profa. Dra. Ana Lima", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "room": "Lab 03", "turma": "T. MD", "spots": 30, "enrolled": 25},
        {"id": str(uuid.uuid4()), "code": "5CCO6093", "name": "Mineração de Processos", "course_id": "cc-palmas", "credits": 4, "workload": 60, "professor": "Prof. Dr. João Oliveira", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "room": "Lab 02", "turma": "T. MP", "spots": 30, "enrolled": 22},
        {"id": str(uuid.uuid4()), "code": "5CCO6027", "name": "Organização de computadores", "course_id": "cc-palmas", "credits": 4, "workload": 60, "professor": "Prof. Dr. Pedro Costa", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "room": "Sala 201", "turma": "T. OC", "spots": 40, "enrolled": 35},
        {"id": str(uuid.uuid4()), "code": "5CCO6032", "name": "Pesquisa operacional", "course_id": "cc-palmas", "credits": 4, "workload": 60, "professor": "Prof. Dr. Lucas Ferreira", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "room": "Sala 302", "turma": "T. PO", "spots": 40, "enrolled": 28},
        {"id": str(uuid.uuid4()), "code": "5CCO6009", "name": "Práticas extensionistas I", "course_id": "cc-palmas", "credits": 4, "workload": 60, "professor": "Coordenação", "schedule_day": "A definir", "schedule_time": "A definir", "room": "A definir", "turma": "T. PE1", "spots": 60, "enrolled": 55},
        {"id": str(uuid.uuid4()), "code": "5CCO6021", "name": "Práticas extensionistas III", "course_id": "cc-palmas", "credits": 4, "workload": 60, "professor": "Coordenação", "schedule_day": "A definir", "schedule_time": "A definir", "room": "A definir", "turma": "T. PE3", "spots": 60, "enrolled": 48},
        {"id": str(uuid.uuid4()), "code": "5CCO6040", "name": "Redes de computadores", "course_id": "cc-palmas", "credits": 4, "workload": 60, "professor": "Prof. Dr. Pedro Costa", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "room": "Lab 01", "turma": "T. RC", "spots": 35, "enrolled": 32},
    ]
    await db.disciplines.insert_many(disciplines_cc)

    # Seed disciplines for other courses (sample)
    disciplines_adm = [
        {"id": str(uuid.uuid4()), "code": "5ADM1001", "name": "Introdução à Administração", "course_id": "adm-mat", "credits": 4, "workload": 60, "professor": "Prof. Dr. Roberto Lima", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "room": "Sala 101", "turma": "T. IA", "spots": 50, "enrolled": 45},
        {"id": str(uuid.uuid4()), "code": "5ADM1002", "name": "Teoria Geral da Administração", "course_id": "adm-mat", "credits": 4, "workload": 60, "professor": "Profa. Dra. Carla Mendes", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "room": "Sala 102", "turma": "T. TGA", "spots": 50, "enrolled": 48},
        {"id": str(uuid.uuid4()), "code": "5ADM1003", "name": "Contabilidade Gerencial", "course_id": "adm-mat", "credits": 4, "workload": 60, "professor": "Prof. Dr. Marcos Silva", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "room": "Sala 103", "turma": "T. CG", "spots": 45, "enrolled": 40},
        {"id": str(uuid.uuid4()), "code": "5ADM1004", "name": "Marketing", "course_id": "adm-mat", "credits": 4, "workload": 60, "professor": "Profa. Dra. Julia Santos", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "room": "Sala 104", "turma": "T. MKT", "spots": 50, "enrolled": 47},
        {"id": str(uuid.uuid4()), "code": "5ADM1005", "name": "Gestão de Pessoas", "course_id": "adm-mat", "credits": 4, "workload": 60, "professor": "Prof. Dr. André Costa", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "room": "Sala 105", "turma": "T. GP", "spots": 45, "enrolled": 42},
    ]
    await db.disciplines.insert_many(disciplines_adm)

    disciplines_dir = [
        {"id": str(uuid.uuid4()), "code": "5DIR1001", "name": "Introdução ao Direito", "course_id": "dir", "credits": 4, "workload": 60, "professor": "Prof. Dr. Paulo Ribeiro", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "room": "Sala 201", "turma": "T. ID", "spots": 60, "enrolled": 58},
        {"id": str(uuid.uuid4()), "code": "5DIR1002", "name": "Direito Constitucional", "course_id": "dir", "credits": 4, "workload": 60, "professor": "Profa. Dra. Fernanda Oliveira", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "room": "Sala 202", "turma": "T. DC", "spots": 60, "enrolled": 55},
        {"id": str(uuid.uuid4()), "code": "5DIR1003", "name": "Direito Civil", "course_id": "dir", "credits": 4, "workload": 60, "professor": "Prof. Dr. Ricardo Alves", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "room": "Sala 203", "turma": "T. DCV", "spots": 60, "enrolled": 57},
        {"id": str(uuid.uuid4()), "code": "5DIR1004", "name": "Direito Penal", "course_id": "dir", "credits": 4, "workload": 60, "professor": "Prof. Dr. Eduardo Santos", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "room": "Sala 204", "turma": "T. DP", "spots": 60, "enrolled": 59},
    ]
    await db.disciplines.insert_many(disciplines_dir)

    disciplines_eng = [
        {"id": str(uuid.uuid4()), "code": "5ECV1001", "name": "Cálculo I", "course_id": "eng-civ", "credits": 4, "workload": 60, "professor": "Prof. Dr. Antônio Ferreira", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "room": "Sala 301", "turma": "T. C1", "spots": 50, "enrolled": 48},
        {"id": str(uuid.uuid4()), "code": "5ECV1002", "name": "Física I", "course_id": "eng-civ", "credits": 4, "workload": 60, "professor": "Prof. Dr. Bruno Martins", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "room": "Sala 302", "turma": "T. F1", "spots": 50, "enrolled": 45},
        {"id": str(uuid.uuid4()), "code": "5ECV1003", "name": "Resistência dos Materiais", "course_id": "eng-civ", "credits": 4, "workload": 60, "professor": "Profa. Dra. Claudia Pereira", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "room": "Lab Estruturas", "turma": "T. RM", "spots": 40, "enrolled": 38},
        {"id": str(uuid.uuid4()), "code": "5ECV1004", "name": "Mecânica dos Solos", "course_id": "eng-civ", "credits": 4, "workload": 60, "professor": "Prof. Dr. Daniel Souza", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "room": "Lab Solos", "turma": "T. MS", "spots": 40, "enrolled": 35},
    ]
    await db.disciplines.insert_many(disciplines_eng)

    disciplines_med = [
        {"id": str(uuid.uuid4()), "code": "5MED1001", "name": "Anatomia Humana", "course_id": "med", "credits": 6, "workload": 90, "professor": "Prof. Dr. Gabriel Nunes", "schedule_day": "Segunda-feira", "schedule_time": "08:00-12:00", "room": "Lab Anatomia", "turma": "T. AH", "spots": 40, "enrolled": 40},
        {"id": str(uuid.uuid4()), "code": "5MED1002", "name": "Fisiologia", "course_id": "med", "credits": 6, "workload": 90, "professor": "Profa. Dra. Helena Castro", "schedule_day": "Terça-feira", "schedule_time": "08:00-12:00", "room": "Sala 401", "turma": "T. FIS", "spots": 40, "enrolled": 40},
        {"id": str(uuid.uuid4()), "code": "5MED1003", "name": "Bioquímica", "course_id": "med", "credits": 4, "workload": 60, "professor": "Prof. Dr. Igor Rocha", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "room": "Lab Bioquímica", "turma": "T. BIO", "spots": 40, "enrolled": 39},
    ]
    await db.disciplines.insert_many(disciplines_med)

    # Seed news
    news_data = [
        {"id": str(uuid.uuid4()), "title": "3ª Etapa da Renovação de Matrícula 2024-1", "date": "Sexta-feira, 16 de Fevereiro de 2024", "link": "#"},
        {"id": str(uuid.uuid4()), "title": "Resultado - Mudança de Turno e Reintegração", "date": "Segunda-feira, 12 de Fevereiro de 2024", "link": "#"},
        {"id": str(uuid.uuid4()), "title": "Atenção aos prazos - Renovação de matrícula 2024-1 (Veteranos)", "date": "Terça-feira, 19 de Dezembro de 2023", "link": "#"},
        {"id": str(uuid.uuid4()), "title": "Calendário Acadêmico e Administrativo (Graduação e Pós)", "date": "Segunda-feira, 4 de Dezembro de 2023", "link": "#"},
        {"id": str(uuid.uuid4()), "title": "Quadro de Horários das Turmas - Oferta de Disciplinas", "date": "Segunda-feira, 4 de Dezembro de 2023", "link": "#"},
    ]
    await db.news.insert_many(news_data)

    # Seed schedules
    schedules_data = [
        {"id": str(uuid.uuid4()), "discipline": "Interação Humano-Computador", "professor": "Prof. Dr. Carlos Silva", "day": "Segunda-feira", "start_time": "08:00", "end_time": "10:00", "room": "Sala 201"},
        {"id": str(uuid.uuid4()), "discipline": "Banco de Dados II", "professor": "Profa. Dra. Maria Santos", "day": "Segunda-feira", "start_time": "10:00", "end_time": "12:00", "room": "Lab 03"},
        {"id": str(uuid.uuid4()), "discipline": "Engenharia de Software", "professor": "Prof. Dr. João Oliveira", "day": "Terça-feira", "start_time": "08:00", "end_time": "10:00", "room": "Sala 105"},
        {"id": str(uuid.uuid4()), "discipline": "Redes de Computadores", "professor": "Prof. Dr. Pedro Costa", "day": "Terça-feira", "start_time": "14:00", "end_time": "16:00", "room": "Lab 01"},
        {"id": str(uuid.uuid4()), "discipline": "Inteligência Artificial", "professor": "Profa. Dra. Ana Lima", "day": "Quarta-feira", "start_time": "08:00", "end_time": "10:00", "room": "Sala 302"},
        {"id": str(uuid.uuid4()), "discipline": "Compiladores", "professor": "Prof. Dr. Lucas Ferreira", "day": "Quinta-feira", "start_time": "10:00", "end_time": "12:00", "room": "Sala 201"},
        {"id": str(uuid.uuid4()), "discipline": "Projeto Integrador", "professor": "Prof. Dr. Carlos Silva", "day": "Sexta-feira", "start_time": "08:00", "end_time": "12:00", "room": "Lab 02"},
    ]
    await db.schedules.insert_many(schedules_data)

    # Seed grades
    grades_data = [
        {"id": str(uuid.uuid4()), "discipline": "Interação Humano-Computador", "av1": 8.5, "av2": 9.0, "av3": None, "final": 8.75, "status": "Aprovado", "absences": 2},
        {"id": str(uuid.uuid4()), "discipline": "Banco de Dados II", "av1": 7.0, "av2": 8.5, "av3": None, "final": 7.75, "status": "Aprovado", "absences": 4},
        {"id": str(uuid.uuid4()), "discipline": "Engenharia de Software", "av1": 9.0, "av2": 8.0, "av3": None, "final": 8.5, "status": "Aprovado", "absences": 0},
        {"id": str(uuid.uuid4()), "discipline": "Redes de Computadores", "av1": 6.5, "av2": 7.0, "av3": 8.0, "final": 7.17, "status": "Aprovado", "absences": 6},
        {"id": str(uuid.uuid4()), "discipline": "Inteligência Artificial", "av1": 9.5, "av2": 9.0, "av3": None, "final": 9.25, "status": "Aprovado", "absences": 1},
        {"id": str(uuid.uuid4()), "discipline": "Compiladores", "av1": None, "av2": None, "av3": None, "final": None, "status": "Cursando", "absences": 3},
    ]
    await db.grades.insert_many(grades_data)

    # Seed messages
    messages_data = [
        {"id": str(uuid.uuid4()), "title": "Aviso sobre Prova de IHC", "sender": "Prof. Dr. Carlos Silva", "date": "15/02/2024", "content": "Prezados alunos, informo que a prova de IHC será realizada no dia 20/02. Estudem os capítulos 1 a 5 do livro base.", "read": False},
        {"id": str(uuid.uuid4()), "title": "Alteração de Sala - Banco de Dados", "sender": "Coordenação", "date": "14/02/2024", "content": "A aula de Banco de Dados II de amanhã será no Lab 05 ao invés do Lab 03.", "read": True},
        {"id": str(uuid.uuid4()), "title": "Entrega do Projeto Final", "sender": "Profa. Dra. Ana Lima", "date": "12/02/2024", "content": "Lembrando que o prazo para entrega do projeto final de IA é dia 28/02. Não serão aceitas entregas após essa data.", "read": True},
        {"id": str(uuid.uuid4()), "title": "Semana Acadêmica 2024", "sender": "Diretório Acadêmico", "date": "10/02/2024", "content": "A Semana Acadêmica de Computação acontecerá entre os dias 18 e 22 de março. Inscrições abertas!", "read": False},
    ]
    await db.messages.insert_many(messages_data)

    # Seed external links
    links_data = [
        {"id": str(uuid.uuid4()), "title": "Biblioteca Digital", "url": "https://biblioteca.uft.edu.br", "description": "Acesso ao acervo digital da universidade", "category": "Recursos"},
        {"id": str(uuid.uuid4()), "title": "Moodle - AVA", "url": "https://virtual.uft.edu.br/", "description": "Ambiente Virtual de Aprendizagem", "category": "Ensino"},
        {"id": str(uuid.uuid4()), "title": "Portal de Periódicos CAPES", "url": "https://www.periodicos.capes.gov.br", "description": "Acesso a periódicos científicos", "category": "Pesquisa"},
        {"id": str(uuid.uuid4()), "title": "Restaurante Universitário", "url": "https://ru.uft.edu.br", "description": "Cardápio e informações do RU", "category": "Serviços"},
        {"id": str(uuid.uuid4()), "title": "Bolsas e Auxílios", "url": "https://proest.uft.edu.br", "description": "Informações sobre programas de assistência estudantil", "category": "Serviços"},
        {"id": str(uuid.uuid4()), "title": "Email Institucional", "url": "https://mail.uft.edu.br", "description": "Acesso ao webmail institucional", "category": "Comunicação"},
    ]
    await db.external_links.insert_many(links_data)

    # Seed processe
    processes_data = [
        {"id": str(uuid.uuid4()), "protocol": "2024/0125478", "type": "Aproveitamento de Disciplina", "status": "Em Análise", "created_at": "10/01/2024", "updated_at": "15/02/2024", "description": "Solicitação de aproveitamento da disciplina Cálculo I cursada em outra instituição."},
        {"id": str(uuid.uuid4()), "protocol": "2024/0098745", "type": "Trancamento Parcial", "status": "Deferido", "created_at": "05/01/2024", "updated_at": "12/01/2024", "description": "Trancamento da disciplina Física II no semestre 2024.1."},
        {"id": str(uuid.uuid4()), "protocol": "2023/0456123", "type": "Revisão de Nota", "status": "Indeferido", "created_at": "15/12/2023", "updated_at": "20/12/2023", "description": "Solicitação de revisão da nota da AV2 de Estrutura de Dados."},
    ]
    await db.processes.insert_many(processes_data)

    logging.info("Database seeded successfully!")

# ============== AUTH HELPERS ==============

def create_token(user_id: str, username: str) -> str:
    payload = {
        "user_id": user_id,
        "username": username,
        "exp": datetime.now(timezone.utc).timestamp() + 86400  # 24 hours
    }
    return jwt.encode(payload, JWT_SECRET, algorithm="HS256")

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        token = credentials.credentials
        payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
        user = await db.users.find_one({"id": payload["user_id"]}, {"_id": 0, "password": 0})
        if not user:
            raise HTTPException(status_code=401, detail="Usuário não encontrado")
        return user
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expirado")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Token inválido")

# ============== ROUTES ==============

@api_router.get("/")
async def root():
    return {"message": "Portal do Aluno API"}

@api_router.post("/auth/login", response_model=TokenResponse)
async def login(data: UserLogin):
    user = await db.users.find_one({"username": data.username}, {"_id": 0})
    if not user:
        raise HTTPException(status_code=401, detail="Usuário ou senha inválidos")
    
    if not bcrypt.checkpw(data.password.encode(), user["password"].encode()):
        raise HTTPException(status_code=401, detail="Usuário ou senha inválidos")
    
    token = create_token(user["id"], user["username"])
    user_response = UserResponse(
        id=user["id"],
        username=user["username"],
        name=user["name"],
        email=user["email"],
        course=user["course"],
        enrollment_number=user["enrollment_number"],
        avatar_url=user.get("avatar_url")
    )
    return TokenResponse(access_token=token, user=user_response)

@api_router.get("/auth/me", response_model=UserResponse)
async def get_me(current_user: dict = Depends(get_current_user)):
    return UserResponse(
        id=current_user["id"],
        username=current_user["username"],
        name=current_user["name"],
        email=current_user["email"],
        course=current_user["course"],
        enrollment_number=current_user["enrollment_number"],
        avatar_url=current_user.get("avatar_url")
    )

@api_router.get("/news", response_model=List[NewsItem])
async def get_news():
    news = await db.news.find({}, {"_id": 0}).to_list(100)
    return news

@api_router.get("/enrollment", response_model=Enrollment)
async def get_enrollment(current_user: dict = Depends(get_current_user)):
    return Enrollment(
        id=current_user["id"],
        student_name=current_user["name"],
        enrollment_number=current_user["enrollment_number"],
        course=f"Curso de {current_user['course']} - {current_user.get('campus', 'Palmas')}",
        campus=current_user.get("campus", "Palmas"),
        status="Vinculado",
        entry_year="2021",
        semester="1o. Semestre / 2026",
        period="8"
    )

# ============== COURSES & DISCIPLINES ROUTES ==============

@api_router.get("/courses", response_model=List[Course])
async def get_courses(current_user: dict = Depends(get_current_user)):
    courses = await db.courses.find({}, {"_id": 0}).to_list(100)
    return courses

@api_router.get("/disciplines", response_model=List[Discipline])
async def get_disciplines(course_id: Optional[str] = None, current_user: dict = Depends(get_current_user)):
    query = {}
    if course_id:
        query["course_id"] = course_id
    disciplines = await db.disciplines.find(query, {"_id": 0}).to_list(1000)
    return disciplines

@api_router.get("/discipline-requests", response_model=List[DisciplineRequest])
async def get_discipline_requests(current_user: dict = Depends(get_current_user)):
    requests = await db.discipline_requests.find({"user_id": current_user["id"]}, {"_id": 0}).to_list(100)
    return requests

@api_router.post("/discipline-requests", response_model=DisciplineRequest)
async def create_discipline_request(data: DisciplineRequestCreate, current_user: dict = Depends(get_current_user)):
    # Get discipline info
    discipline = await db.disciplines.find_one({"id": data.discipline_id}, {"_id": 0})
    if not discipline:
        raise HTTPException(status_code=404, detail="Disciplina não encontrada")
    
    # Check if already requested
    existing = await db.discipline_requests.find_one({
        "user_id": current_user["id"],
        "discipline_id": data.discipline_id
    })
    if existing:
        raise HTTPException(status_code=400, detail="Disciplina já solicitada")
    
    new_request = {
        "id": str(uuid.uuid4()),
        "discipline_id": data.discipline_id,
        "discipline_name": discipline["name"],
        "discipline_code": discipline["code"],
        "turma": discipline["turma"],
        "status": "Solicitada",
        "request_date": datetime.now(timezone.utc).strftime("%d de %B de %Y").replace("January", "Janeiro").replace("February", "Fevereiro").replace("March", "Março"),
        "priority": data.priority,
        "user_id": current_user["id"]
    }
    await db.discipline_requests.insert_one(new_request)
    if "_id" in new_request:
        del new_request["_id"]
    return new_request

@api_router.delete("/discipline-requests/{request_id}")
async def delete_discipline_request(request_id: str, current_user: dict = Depends(get_current_user)):
    result = await db.discipline_requests.delete_one({"id": request_id, "user_id": current_user["id"]})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Solicitação não encontrada")
    return {"success": True}

@api_router.put("/discipline-requests/{request_id}/cancel")
async def cancel_discipline_request(request_id: str, current_user: dict = Depends(get_current_user)):
    result = await db.discipline_requests.update_one(
        {"id": request_id, "user_id": current_user["id"]},
        {"$set": {"status": "Solicitação cancelada"}}
    )
    if result.modified_count == 0:
        raise HTTPException(status_code=404, detail="Solicitação não encontrada")
    return {"success": True}

@api_router.get("/schedules", response_model=List[Schedule])
async def get_schedules(current_user: dict = Depends(get_current_user)):
    schedules = await db.schedules.find({}, {"_id": 0}).to_list(100)
    return schedules

@api_router.get("/grades", response_model=List[Grade])
async def get_grades(current_user: dict = Depends(get_current_user)):
    grades = await db.grades.find({}, {"_id": 0}).to_list(100)
    return grades

@api_router.get("/messages", response_model=List[Message])
async def get_messages(current_user: dict = Depends(get_current_user)):
    messages = await db.messages.find({}, {"_id": 0}).to_list(100)
    return messages

@api_router.put("/messages/{message_id}/read")
async def mark_message_read(message_id: str, current_user: dict = Depends(get_current_user)):
    result = await db.messages.update_one({"id": message_id}, {"$set": {"read": True}})
    if result.modified_count == 0:
        raise HTTPException(status_code=404, detail="Mensagem não encontrada")
    return {"success": True}

@api_router.get("/external-links", response_model=List[ExternalLink])
async def get_external_links(current_user: dict = Depends(get_current_user)):
    links = await db.external_links.find({}, {"_id": 0}).to_list(100)
    return links

@api_router.get("/processes", response_model=List[Process])
async def get_processes(current_user: dict = Depends(get_current_user)):
    processes = await db.processes.find({}, {"_id": 0}).to_list(100)
    return processes

@api_router.post("/processes", response_model=Process)
async def create_process(process_type: str, description: str, current_user: dict = Depends(get_current_user)):
    new_process = {
        "id": str(uuid.uuid4()),
        "protocol": f"2024/{str(uuid.uuid4())[:6].upper()}",
        "type": process_type,
        "status": "Aberto",
        "created_at": datetime.now(timezone.utc).strftime("%d/%m/%Y"),
        "updated_at": datetime.now(timezone.utc).strftime("%d/%m/%Y"),
        "description": description
    }
    await db.processes.insert_one(new_process)
    if "_id" in new_process:
        del new_process["_id"]
    return new_process

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("startup")
async def startup_event():
    await seed_database()

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()

import React, { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import DashboardLayout from '../components/DashboardLayout';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { Badge } from '../components/ui/badge';
import { Button } from '../components/ui/button';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '../components/ui/tabs';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../components/ui/table';
import { ScrollArea } from '../components/ui/scroll-area';
import { Input } from '../components/ui/input';
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '../components/ui/select';
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogFooter,
  DialogDescription,
} from '../components/ui/dialog';
import { 
  FileText, 
  Plus, 
  Trash2, 
  Calendar, 
  Clock, 
  Users, 
  MapPin,
  CheckCircle,
  XCircle,
  AlertCircle,
  GraduationCap,
  History,
  BookOpen,
  Search,
  Filter
} from 'lucide-react';
import axios from 'axios';
import { toast } from 'sonner';

const API_URL = process.env.REACT_APP_BACKEND_URL;

const MatriculaPage = () => {
  const { getAuthHeaders, user } = useAuth();
  const [enrollment, setEnrollment] = useState(null);
  const [courses, setCourses] = useState([]);
  const [disciplines, setDisciplines] = useState([]);
  const [allDisciplines, setAllDisciplines] = useState([]);
  const [requests, setRequests] = useState([]);
  const [selectedCourse, setSelectedCourse] = useState('cc-palmas');
  const [loading, setLoading] = useState(true);
  const [selectedDiscipline, setSelectedDiscipline] = useState(null);
  const [showConfirmDialog, setShowConfirmDialog] = useState(false);
  const [searchTerm, setSearchTerm] = useState('');
  const [allCoursesFilter, setAllCoursesFilter] = useState('all');

  useEffect(() => {
    fetchData();
  }, []);

  useEffect(() => {
    if (selectedCourse) {
      fetchDisciplines(selectedCourse);
    }
  }, [selectedCourse]);

  const fetchData = async () => {
    try {
      const headers = getAuthHeaders();
      const [enrollmentRes, coursesRes, requestsRes, allDisciplinesRes] = await Promise.all([
        axios.get(`${API_URL}/api/enrollment`, { headers }),
        axios.get(`${API_URL}/api/courses`, { headers }),
        axios.get(`${API_URL}/api/discipline-requests`, { headers }),
        axios.get(`${API_URL}/api/disciplines`, { headers }),
      ]);
      setEnrollment(enrollmentRes.data);
      setCourses(coursesRes.data);
      setRequests(requestsRes.data);
      setAllDisciplines(allDisciplinesRes.data);
    } catch (error) {
      console.error('Error fetching data:', error);
      toast.error('Erro ao carregar dados');
    } finally {
      setLoading(false);
    }
  };

  const fetchDisciplines = async (courseId) => {
    try {
      const response = await axios.get(`${API_URL}/api/disciplines?course_id=${courseId}`, {
        headers: getAuthHeaders()
      });
      setDisciplines(response.data);
    } catch (error) {
      console.error('Error fetching disciplines:', error);
    }
  };

  const handleRequestDiscipline = async () => {
    if (!selectedDiscipline) return;
    
    try {
      const response = await axios.post(`${API_URL}/api/discipline-requests`, {
        discipline_id: selectedDiscipline.id,
        priority: requests.length + 1
      }, { headers: getAuthHeaders() });
      
      setRequests([...requests, response.data]);
      toast.success('Disciplina solicitada com sucesso!');
      setShowConfirmDialog(false);
      setSelectedDiscipline(null);
    } catch (error) {
      toast.error(error.response?.data?.detail || 'Erro ao solicitar disciplina');
    }
  };

  const handleCancelRequest = async (requestId) => {
    try {
      await axios.put(`${API_URL}/api/discipline-requests/${requestId}/cancel`, {}, {
        headers: getAuthHeaders()
      });
      setRequests(requests.map(r => 
        r.id === requestId ? { ...r, status: 'Solicitação cancelada' } : r
      ));
      toast.success('Solicitação cancelada');
    } catch (error) {
      toast.error('Erro ao cancelar solicitação');
    }
  };

  const handleDeleteRequest = async (requestId) => {
    try {
      await axios.delete(`${API_URL}/api/discipline-requests/${requestId}`, {
        headers: getAuthHeaders()
      });
      setRequests(requests.filter(r => r.id !== requestId));
      toast.success('Solicitação removida');
    } catch (error) {
      toast.error('Erro ao remover solicitação');
    }
  };

  const getStatusConfig = (status) => {
    const configs = {
      'Solicitada': { color: 'bg-yellow-100 text-yellow-700 border-yellow-200', icon: AlertCircle },
      'Aceita/Matriculada': { color: 'bg-green-100 text-green-700 border-green-200', icon: CheckCircle },
      'Solicitação cancelada': { color: 'bg-red-100 text-red-700 border-red-200', icon: XCircle },
    };
    return configs[status] || configs['Solicitada'];
  };

  const isAlreadyRequested = (disciplineId) => {
    return requests.some(r => r.discipline_id === disciplineId && r.status !== 'Solicitação cancelada');
  };

  // Filter disciplines for "All Courses" tab
  const filteredAllDisciplines = allDisciplines.filter(d => {
    const matchesSearch = d.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         d.code.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         d.professor.toLowerCase().includes(searchTerm.toLowerCase());
    const matchesCourse = allCoursesFilter === 'all' || d.course_id === allCoursesFilter;
    return matchesSearch && matchesCourse;
  });

  // Get history of requests (all requests including cancelled)
  const requestHistory = requests.filter(r => r.status === 'Solicitação cancelada' || r.status === 'Aceita/Matriculada');
  
  // Get active requests (pending or accepted)
  const activeRequests = requests.filter(r => r.status !== 'Solicitação cancelada');

  // Get course name by ID
  const getCourseName = (courseId) => {
    const course = courses.find(c => c.id === courseId);
    return course ? course.name : courseId;
  };

  if (loading) {
    return (
      <DashboardLayout>
        <div className="flex items-center justify-center h-64">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600"></div>
        </div>
      </DashboardLayout>
    );
  }

  return (
    <DashboardLayout>
      <div className="fade-in">
        <div className="flex items-center gap-3 mb-6">
          <div className="w-12 h-12 bg-blue-100 rounded-xl flex items-center justify-center">
            <FileText className="h-6 w-6 text-blue-600" />
          </div>
          <div>
            <h1 className="font-heading text-2xl font-bold text-slate-900">Matrícula (Solicitações)</h1>
            <p className="text-slate-600">Gerenciamento de disciplinas e solicitações</p>
          </div>
        </div>

        {/* Enrollment Info */}
        {enrollment && (
          <Card className="shadow-sm border-slate-100 mb-6" data-testid="enrollment-info">
            <CardContent className="py-4">
              <div className="grid md:grid-cols-2 gap-4">
                <div>
                  <p className="text-sm text-slate-500">Matrícula: <span className="font-semibold text-slate-900">{enrollment.enrollment_number}</span></p>
                  <p className="text-sm text-slate-500">Curso: <span className="font-medium text-slate-700">{enrollment.course}</span></p>
                </div>
                <div className="text-right">
                  <p className="text-sm text-slate-500">Período de Matrícula: <span className="font-semibold text-slate-900">{enrollment.semester}</span></p>
                  <p className="text-sm text-slate-500">Período Atual: <span className="font-semibold text-slate-900">{enrollment.period}</span></p>
                </div>
              </div>
            </CardContent>
          </Card>
        )}

        <Tabs defaultValue="solicitar" className="w-full">
          <TabsList className="mb-4 flex-wrap h-auto gap-1">
            <TabsTrigger value="solicitar" data-testid="tab-solicitar" className="flex items-center gap-2">
              <Plus className="h-4 w-4" />
              Solicitar Matrícula
            </TabsTrigger>
            <TabsTrigger value="solicitacoes" data-testid="tab-solicitacoes" className="flex items-center gap-2">
              <FileText className="h-4 w-4" />
              Minhas Solicitações
            </TabsTrigger>
            <TabsTrigger value="historico" data-testid="tab-historico" className="flex items-center gap-2">
              <History className="h-4 w-4" />
              Histórico
            </TabsTrigger>
            <TabsTrigger value="todos-cursos" data-testid="tab-todos-cursos" className="flex items-center gap-2">
              <BookOpen className="h-4 w-4" />
              Todos os Cursos
            </TabsTrigger>
          </TabsList>

          {/* Solicitar Matrícula Tab */}
          <TabsContent value="solicitar">
            <Card className="shadow-sm border-slate-100 mb-4">
              <CardContent className="py-4">
                <div className="flex flex-wrap items-center gap-4">
                  <div className="flex items-center gap-2">
                    <span className="text-sm font-medium text-slate-700">Turmas ofertadas para o curso:</span>
                    <Select value={selectedCourse} onValueChange={setSelectedCourse}>
                      <SelectTrigger className="w-[320px]" data-testid="course-filter">
                        <SelectValue />
                      </SelectTrigger>
                      <SelectContent>
                        {courses.map((course) => (
                          <SelectItem key={course.id} value={course.id}>
                            Curso de {course.name} - {course.campus}
                          </SelectItem>
                        ))}
                      </SelectContent>
                    </Select>
                  </div>
                </div>
              </CardContent>
            </Card>

            <Card className="shadow-sm border-slate-100" data-testid="disciplines-list">
              <CardHeader className="pb-2">
                <div className="flex items-center justify-between">
                  <CardTitle className="text-lg font-heading">Disciplinas Disponíveis</CardTitle>
                  <span className="text-sm text-slate-500">{disciplines.length} disciplina(s)</span>
                </div>
              </CardHeader>
              <CardContent className="p-0">
                <ScrollArea className="h-[500px]">
                  <Table>
                    <TableHeader>
                      <TableRow className="bg-slate-50">
                        <TableHead className="font-semibold">Disciplina</TableHead>
                        <TableHead className="font-semibold">Turma</TableHead>
                        <TableHead className="font-semibold">Professor</TableHead>
                        <TableHead className="font-semibold">Horário</TableHead>
                        <TableHead className="font-semibold">Vagas</TableHead>
                        <TableHead className="font-semibold w-24">Ação</TableHead>
                      </TableRow>
                    </TableHeader>
                    <TableBody>
                      {disciplines.map((discipline) => {
                        const isRequested = isAlreadyRequested(discipline.id);
                        const isFull = discipline.enrolled >= discipline.spots;
                        return (
                          <TableRow 
                            key={discipline.id} 
                            className={isRequested ? 'bg-green-50/50' : ''}
                            data-testid={`discipline-row-${discipline.id}`}
                          >
                            <TableCell>
                              <div>
                                <p className="font-medium text-slate-900">{discipline.name}</p>
                                <p className="text-xs text-slate-500">({discipline.code})</p>
                              </div>
                            </TableCell>
                            <TableCell>
                              <span className="text-blue-600 font-medium">{discipline.turma}</span>
                            </TableCell>
                            <TableCell className="text-slate-600">{discipline.professor}</TableCell>
                            <TableCell>
                              <div className="text-sm">
                                <p className="text-slate-700">{discipline.schedule_day}</p>
                                <p className="text-slate-500">{discipline.schedule_time}</p>
                              </div>
                            </TableCell>
                            <TableCell>
                              <div className="flex items-center gap-1">
                                <Users className="h-4 w-4 text-slate-400" />
                                <span className={isFull ? 'text-red-600' : 'text-slate-600'}>
                                  {discipline.enrolled}/{discipline.spots}
                                </span>
                              </div>
                            </TableCell>
                            <TableCell>
                              {isRequested ? (
                                <Badge className="bg-green-100 text-green-700 border-green-200">
                                  <CheckCircle className="h-3 w-3 mr-1" />
                                  Solicitada
                                </Badge>
                              ) : (
                                <Button
                                  size="sm"
                                  variant="outline"
                                  className="text-blue-600 border-blue-200 hover:bg-blue-50"
                                  disabled={isFull}
                                  onClick={() => {
                                    setSelectedDiscipline(discipline);
                                    setShowConfirmDialog(true);
                                  }}
                                  data-testid={`request-btn-${discipline.id}`}
                                >
                                  <Plus className="h-4 w-4 mr-1" />
                                  Solicitar
                                </Button>
                              )}
                            </TableCell>
                          </TableRow>
                        );
                      })}
                    </TableBody>
                  </Table>
                </ScrollArea>
              </CardContent>
            </Card>
          </TabsContent>
          {/* Minhas Solicitações Tab */}
          <TabsContent value="solicitacoes">
            <Card className="shadow-sm border-slate-100" data-testid="requests-table">
              <CardHeader className="pb-2">
                <div className="flex items-center justify-between">
                  <CardTitle className="text-lg font-heading">Disciplinas Solicitadas</CardTitle>
                  <span className="text-sm text-slate-500">{activeRequests.length} disciplina(s) ativa(s)</span>
                </div>
              </CardHeader>
              <CardContent className="p-0">
                {activeRequests.length > 0 ? (
                  <Table>
                    <TableHeader>
                      <TableRow className="bg-slate-50">
                        <TableHead className="font-semibold">Disciplina</TableHead>
                        <TableHead className="font-semibold">Turma</TableHead>
                        <TableHead className="font-semibold">Situação</TableHead>
                        <TableHead className="font-semibold">Data de Solicitação</TableHead>
                        <TableHead className="font-semibold">Prioridade</TableHead>
                        <TableHead className="font-semibold w-12"></TableHead>
                      </TableRow>
                    </TableHeader>
                    <TableBody>
                      {activeRequests.map((request) => {
                        const config = getStatusConfig(request.status);
                        return (
                          <TableRow key={request.id} data-testid={`request-row-${request.id}`}>
                            <TableCell>
                              <div>
                                <p className="font-medium text-slate-900">{request.discipline_name}</p>
                                <p className="text-xs text-slate-500">({request.discipline_code})</p>
                              </div>
                            </TableCell>
                            <TableCell>
                              <span className="text-blue-600 font-medium">{request.turma}</span>
                            </TableCell>
                            <TableCell>
                              <Badge variant="outline" className={config.color}>
                                {request.status}
                              </Badge>
                            </TableCell>
                            <TableCell className="text-slate-600">{request.request_date}</TableCell>
                            <TableCell className="text-center font-medium">{request.priority}</TableCell>
                            <TableCell>
                              <Button
                                variant="ghost"
                                size="icon"
                                className="h-8 w-8 text-slate-400 hover:text-red-600"
                                onClick={() => handleDeleteRequest(request.id)}
                                data-testid={`delete-request-${request.id}`}
                              >
                                <Trash2 className="h-4 w-4" />
                              </Button>
                            </TableCell>
                          </TableRow>
                        );
                      })}
                    </TableBody>
                  </Table>
                ) : (
                  <div className="text-center py-12 text-slate-500">
                    <GraduationCap className="h-12 w-12 mx-auto mb-3 text-slate-300" />
                    <p>Nenhuma disciplina solicitada</p>
                    <p className="text-sm">Vá para a aba "Solicitar Matrícula" para solicitar</p>
                  </div>
                )}
              </CardContent>
            </Card>

            {/* Schedule Preview */}
            <Card className="shadow-sm border-slate-100 mt-4" data-testid="schedule-preview">
              <CardHeader className="pb-2">
                <CardTitle className="text-lg font-heading">Quadro de Horários</CardTitle>
              </CardHeader>
              <CardContent>
                <div className="overflow-x-auto">
                  <table className="w-full border-collapse text-sm">
                    <thead>
                      <tr className="bg-slate-100">
                        <th className="border border-slate-200 p-2 text-left">Horário</th>
                        <th className="border border-slate-200 p-2 text-center">Segunda</th>
                        <th className="border border-slate-200 p-2 text-center">Terça</th>
                        <th className="border border-slate-200 p-2 text-center">Quarta</th>
                        <th className="border border-slate-200 p-2 text-center">Quinta</th>
                        <th className="border border-slate-200 p-2 text-center">Sexta</th>
                      </tr>
                    </thead>
                    <tbody>
                      {['08:00-11:40', '14:00-17:40', '19:00-22:40'].map((time) => (
                        <tr key={time}>
                          <td className="border border-slate-200 p-2 font-medium bg-slate-50">{time}</td>
                          {['Segunda-feira', 'Terça-feira', 'Quarta-feira', 'Quinta-feira', 'Sexta-feira'].map((day) => {
                            const requestedDisciplines = activeRequests
                              .map(r => disciplines.find(d => d.id === r.discipline_id))
                              .filter(d => d && d.schedule_day === day && d.schedule_time === time);
                            
                            return (
                              <td key={day} className="border border-slate-200 p-1 text-center">
                                {requestedDisciplines.map((d) => (
                                  <div 
                                    key={d.id} 
                                    className="bg-green-100 text-green-800 text-xs p-1 rounded mb-1"
                                  >
                                    <p className="font-medium truncate">{d.name.substring(0, 20)}...</p>
                                    <p className="text-green-600">{d.turma}</p>
                                  </div>
                                ))}
                              </td>
                            );
                          })}
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </CardContent>
            </Card>
          </TabsContent>

          {/* Histórico Tab */}
          <TabsContent value="historico">
            <Card className="shadow-sm border-slate-100" data-testid="history-table">
              <CardHeader className="pb-2">
                <div className="flex items-center justify-between">
                  <CardTitle className="text-lg font-heading">Histórico de Solicitações</CardTitle>
                  <span className="text-sm text-slate-500">{requests.length} registro(s)</span>
                </div>
              </CardHeader>
              <CardContent className="p-0">
                {requests.length > 0 ? (
                  <Table>
                    <TableHeader>
                      <TableRow className="bg-slate-50">
                        <TableHead className="font-semibold">Disciplina</TableHead>
                        <TableHead className="font-semibold">Código</TableHead>
                        <TableHead className="font-semibold">Turma</TableHead>
                        <TableHead className="font-semibold">Situação</TableHead>
                        <TableHead className="font-semibold">Data</TableHead>
                      </TableRow>
                    </TableHeader>
                    <TableBody>
                      {requests.map((request) => {
                        const config = getStatusConfig(request.status);
                        const StatusIcon = config.icon;
                        return (
                          <TableRow key={request.id} data-testid={`history-row-${request.id}`}>
                            <TableCell>
                              <p className="font-medium text-slate-900">{request.discipline_name}</p>
                            </TableCell>
                            <TableCell className="text-slate-500">{request.discipline_code}</TableCell>
                            <TableCell>
                              <span className="text-blue-600 font-medium">{request.turma}</span>
                            </TableCell>
                            <TableCell>
                              <Badge variant="outline" className={`${config.color} flex items-center gap-1 w-fit`}>
                                <StatusIcon className="h-3 w-3" />
                                {request.status}
                              </Badge>
                            </TableCell>
                            <TableCell className="text-slate-600">{request.request_date}</TableCell>
                          </TableRow>
                        );
                      })}
                    </TableBody>
                  </Table>
                ) : (
                  <div className="text-center py-12 text-slate-500">
                    <History className="h-12 w-12 mx-auto mb-3 text-slate-300" />
                    <p>Nenhum histórico de solicitações</p>
                    <p className="text-sm">Suas solicitações anteriores aparecerão aqui</p>
                  </div>
                )}
              </CardContent>
            </Card>
          </TabsContent>

          {/* Todos os Cursos Tab */}
          <TabsContent value="todos-cursos">
            <Card className="shadow-sm border-slate-100 mb-4">
              <CardContent className="py-4">
                <div className="flex flex-wrap items-center gap-4">
                  <div className="relative flex-1 min-w-[250px]">
                    <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 h-4 w-4 text-slate-400" />
                    <Input
                      placeholder="Buscar disciplina, código ou professor..."
                      value={searchTerm}
                      onChange={(e) => setSearchTerm(e.target.value)}
                      className="pl-10"
                      data-testid="search-all-disciplines"
                    />
                  </div>
                  <div className="flex items-center gap-2">
                    <Filter className="h-4 w-4 text-slate-500" />
                    <Select value={allCoursesFilter} onValueChange={setAllCoursesFilter}>
                      <SelectTrigger className="w-[280px]" data-testid="all-courses-filter">
                        <SelectValue placeholder="Filtrar por curso" />
                      </SelectTrigger>
                      <SelectContent>
                        <SelectItem value="all">Todos os cursos</SelectItem>
                        {courses.map((course) => (
                          <SelectItem key={course.id} value={course.id}>
                            {course.name}{course.campus && course.campus !== 'Palmas' ? ` - ${course.campus}` : ''}
                          </SelectItem>
                        ))}
                      </SelectContent>
                    </Select>
                  </div>
                </div>
              </CardContent>
            </Card>

            <Card className="shadow-sm border-slate-100" data-testid="all-disciplines-list">
              <CardHeader className="pb-2">
                <div className="flex items-center justify-between">
                  <CardTitle className="text-lg font-heading">Disciplinas de Todos os Cursos</CardTitle>
                  <span className="text-sm text-slate-500">{filteredAllDisciplines.length} disciplina(s)</span>
                </div>
              </CardHeader>
              <CardContent className="p-0">
                <ScrollArea className="h-[500px]">
                  <Table>
                    <TableHeader>
                      <TableRow className="bg-slate-50">
                        <TableHead className="font-semibold">Disciplina</TableHead>
                        <TableHead className="font-semibold">Curso</TableHead>
                        <TableHead className="font-semibold">Professor</TableHead>
                        <TableHead className="font-semibold">Horário</TableHead>
                        <TableHead className="font-semibold">Vagas</TableHead>
                        <TableHead className="font-semibold w-24">Ação</TableHead>
                      </TableRow>
                    </TableHeader>
                    <TableBody>
                      {filteredAllDisciplines.map((discipline) => {
                        const isRequested = isAlreadyRequested(discipline.id);
                        const isFull = discipline.enrolled >= discipline.spots;
                        return (
                          <TableRow 
                            key={discipline.id} 
                            className={isRequested ? 'bg-green-50/50' : ''}
                            data-testid={`all-discipline-row-${discipline.id}`}
                          >
                            <TableCell>
                              <div>
                                <p className="font-medium text-slate-900">{discipline.name}</p>
                                <p className="text-xs text-slate-500">({discipline.code})</p>
                              </div>
                            </TableCell>
                            <TableCell>
                              <Badge variant="outline" className="text-xs">
                                {getCourseName(discipline.course_id)}
                              </Badge>
                            </TableCell>
                            <TableCell className="text-slate-600 text-sm">{discipline.professor}</TableCell>
                            <TableCell>
                              <div className="text-sm">
                                <p className="text-slate-700">{discipline.schedule_day}</p>
                                <p className="text-slate-500">{discipline.schedule_time}</p>
                              </div>
                            </TableCell>
                            <TableCell>
                              <div className="flex items-center gap-1">
                                <Users className="h-4 w-4 text-slate-400" />
                                <span className={isFull ? 'text-red-600' : 'text-slate-600'}>
                                  {discipline.enrolled}/{discipline.spots}
                                </span>
                              </div>
                            </TableCell>
                            <TableCell>
                              {isRequested ? (
                                <Badge className="bg-green-100 text-green-700 border-green-200">
                                  <CheckCircle className="h-3 w-3 mr-1" />
                                  Solicitada
                                </Badge>
                              ) : (
                                <Button
                                  size="sm"
                                  variant="outline"
                                  className="text-blue-600 border-blue-200 hover:bg-blue-50"
                                  disabled={isFull}
                                  onClick={() => {
                                    setSelectedDiscipline(discipline);
                                    setShowConfirmDialog(true);
                                  }}
                                  data-testid={`all-request-btn-${discipline.id}`}
                                >
                                  <Plus className="h-4 w-4 mr-1" />
                                  Solicitar
                                </Button>
                              )}
                            </TableCell>
                          </TableRow>
                        );
                      })}
                    </TableBody>
                  </Table>
                </ScrollArea>
              </CardContent>
            </Card>
          </TabsContent>
        </Tabs>

        {/* Confirm Dialog */}
        <Dialog open={showConfirmDialog} onOpenChange={setShowConfirmDialog}>
          <DialogContent>
            <DialogHeader>
              <DialogTitle>Confirmar Solicitação</DialogTitle>
              <DialogDescription>
                Confirme os dados da disciplina que deseja solicitar matrícula.
              </DialogDescription>
            </DialogHeader>
            {selectedDiscipline && (
              <div className="py-4">
                <p className="text-slate-700 mb-4">
                  Deseja solicitar a disciplina:
                </p>
                <div className="bg-slate-50 p-4 rounded-lg">
                  <p className="font-semibold text-slate-900">{selectedDiscipline.name}</p>
                  <p className="text-sm text-slate-600">Código: {selectedDiscipline.code}</p>
                  <p className="text-sm text-slate-600">Turma: {selectedDiscipline.turma}</p>
                  <p className="text-sm text-slate-600">Professor: {selectedDiscipline.professor}</p>
                  <p className="text-sm text-slate-600">Horário: {selectedDiscipline.schedule_day} - {selectedDiscipline.schedule_time}</p>
                </div>
              </div>
            )}
            <DialogFooter>
              <Button variant="outline" onClick={() => setShowConfirmDialog(false)}>
                Cancelar
              </Button>
              <Button onClick={handleRequestDiscipline} className="bg-blue-600 hover:bg-blue-700">
                Confirmar Solicitação
              </Button>
            </DialogFooter>
          </DialogContent>
        </Dialog>
      </div>
    </DashboardLayout>
  );
};

export default MatriculaPage;

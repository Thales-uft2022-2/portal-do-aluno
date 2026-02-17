import React, { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import DashboardLayout from '../components/DashboardLayout';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { Badge } from '../components/ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../components/ui/table';
import { Progress } from '../components/ui/progress';
import { GraduationCap, AlertCircle } from 'lucide-react';
import axios from 'axios';

const API_URL = process.env.REACT_APP_BACKEND_URL;

const NotasPage = () => {
  const { getAuthHeaders } = useAuth();
  const [grades, setGrades] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchGrades = async () => {
      try {
        const response = await axios.get(`${API_URL}/api/grades`, {
          headers: getAuthHeaders()
        });
        setGrades(response.data);
      } catch (error) {
        console.error('Error fetching grades:', error);
      } finally {
        setLoading(false);
      }
    };
    fetchGrades();
  }, [getAuthHeaders]);

  if (loading) {
    return (
      <DashboardLayout>
        <div className="flex items-center justify-center h-64">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-violet-600"></div>
        </div>
      </DashboardLayout>
    );
  }

  const getStatusBadge = (status) => {
    const statusConfig = {
      'Aprovado': 'bg-green-100 text-green-700 border-green-200',
      'Reprovado': 'bg-red-100 text-red-700 border-red-200',
      'Cursando': 'bg-blue-100 text-blue-700 border-blue-200',
      'Reprovado por Falta': 'bg-orange-100 text-orange-700 border-orange-200',
    };
    return statusConfig[status] || 'bg-slate-100 text-slate-700 border-slate-200';
  };

  const formatGrade = (grade) => {
    if (grade === null || grade === undefined) return '-';
    return grade.toFixed(1);
  };

  const getGradeColor = (grade) => {
    if (grade === null || grade === undefined) return 'text-slate-400';
    if (grade >= 7) return 'text-green-600';
    if (grade >= 5) return 'text-yellow-600';
    return 'text-red-600';
  };

  const calculateAverage = () => {
    const validGrades = grades.filter(g => g.final !== null);
    if (validGrades.length === 0) return null;
    const sum = validGrades.reduce((acc, g) => acc + g.final, 0);
    return (sum / validGrades.length).toFixed(2);
  };

  const average = calculateAverage();

  return (
    <DashboardLayout>
      <div className="fade-in">
        <div className="flex items-center gap-3 mb-6">
          <div className="w-12 h-12 bg-violet-100 rounded-xl flex items-center justify-center">
            <GraduationCap className="h-6 w-6 text-violet-600" />
          </div>
          <div>
            <h1 className="font-heading text-2xl font-bold text-slate-900">Notas</h1>
            <p className="text-slate-600">Acompanhamento de notas e faltas</p>
          </div>
        </div>

        {/* Summary Card */}
        {average && (
          <Card className="shadow-sm border-slate-100 mb-6" data-testid="grades-summary">
            <CardContent className="py-4">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm text-slate-500">Coeficiente de Rendimento</p>
                  <p className="text-3xl font-bold text-slate-900">{average}</p>
                </div>
                <div className="w-32">
                  <Progress value={parseFloat(average) * 10} className="h-2" />
                </div>
              </div>
            </CardContent>
          </Card>
        )}

        {/* Desktop Table View */}
        <Card className="shadow-sm border-slate-100 hidden md:block" data-testid="grades-table">
          <CardContent className="p-0">
            <Table>
              <TableHeader>
                <TableRow className="bg-slate-50">
                  <TableHead className="font-semibold">Disciplina</TableHead>
                  <TableHead className="font-semibold text-center">AV1</TableHead>
                  <TableHead className="font-semibold text-center">AV2</TableHead>
                  <TableHead className="font-semibold text-center">AV3</TableHead>
                  <TableHead className="font-semibold text-center">Final</TableHead>
                  <TableHead className="font-semibold text-center">Faltas</TableHead>
                  <TableHead className="font-semibold">Status</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {grades.map((grade) => (
                  <TableRow key={grade.id} className="hover:bg-slate-50" data-testid={`grade-row-${grade.id}`}>
                    <TableCell className="font-medium text-slate-900">
                      {grade.discipline}
                    </TableCell>
                    <TableCell className={`text-center font-medium ${getGradeColor(grade.av1)}`}>
                      {formatGrade(grade.av1)}
                    </TableCell>
                    <TableCell className={`text-center font-medium ${getGradeColor(grade.av2)}`}>
                      {formatGrade(grade.av2)}
                    </TableCell>
                    <TableCell className={`text-center font-medium ${getGradeColor(grade.av3)}`}>
                      {formatGrade(grade.av3)}
                    </TableCell>
                    <TableCell className={`text-center font-bold ${getGradeColor(grade.final)}`}>
                      {formatGrade(grade.final)}
                    </TableCell>
                    <TableCell className="text-center">
                      <div className="flex items-center justify-center gap-1">
                        <span className={grade.absences > 5 ? 'text-red-600 font-medium' : 'text-slate-600'}>
                          {grade.absences}
                        </span>
                        {grade.absences > 5 && (
                          <AlertCircle className="h-4 w-4 text-red-500" />
                        )}
                      </div>
                    </TableCell>
                    <TableCell>
                      <Badge variant="outline" className={getStatusBadge(grade.status)}>
                        {grade.status}
                      </Badge>
                    </TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </CardContent>
        </Card>

        {/* Mobile Card View */}
        <div className="md:hidden space-y-4">
          {grades.map((grade) => (
            <Card key={grade.id} className="shadow-sm border-slate-100" data-testid={`grade-card-${grade.id}`}>
              <CardHeader className="pb-2">
                <div className="flex items-center justify-between">
                  <CardTitle className="text-base font-semibold">{grade.discipline}</CardTitle>
                  <Badge variant="outline" className={getStatusBadge(grade.status)}>
                    {grade.status}
                  </Badge>
                </div>
              </CardHeader>
              <CardContent className="pt-2">
                <div className="grid grid-cols-4 gap-2 mb-3">
                  <div className="text-center">
                    <p className="text-xs text-slate-500">AV1</p>
                    <p className={`font-semibold ${getGradeColor(grade.av1)}`}>{formatGrade(grade.av1)}</p>
                  </div>
                  <div className="text-center">
                    <p className="text-xs text-slate-500">AV2</p>
                    <p className={`font-semibold ${getGradeColor(grade.av2)}`}>{formatGrade(grade.av2)}</p>
                  </div>
                  <div className="text-center">
                    <p className="text-xs text-slate-500">AV3</p>
                    <p className={`font-semibold ${getGradeColor(grade.av3)}`}>{formatGrade(grade.av3)}</p>
                  </div>
                  <div className="text-center">
                    <p className="text-xs text-slate-500">Final</p>
                    <p className={`font-bold ${getGradeColor(grade.final)}`}>{formatGrade(grade.final)}</p>
                  </div>
                </div>
                <div className="flex items-center gap-2 text-sm text-slate-600">
                  <span>Faltas: {grade.absences}</span>
                  {grade.absences > 5 && (
                    <AlertCircle className="h-4 w-4 text-red-500" />
                  )}
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      </div>
    </DashboardLayout>
  );
};

export default NotasPage;

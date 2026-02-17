import React, { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import DashboardLayout from '../components/DashboardLayout';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { Badge } from '../components/ui/badge';
import { Separator } from '../components/ui/separator';
import { FileText, User, MapPin, Calendar, BookOpen, Clock, Hash } from 'lucide-react';
import axios from 'axios';

const API_URL = process.env.REACT_APP_BACKEND_URL;

const MatriculaPage = () => {
  const { getAuthHeaders } = useAuth();
  const [enrollment, setEnrollment] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchEnrollment = async () => {
      try {
        const response = await axios.get(`${API_URL}/api/enrollment`, {
          headers: getAuthHeaders()
        });
        setEnrollment(response.data);
      } catch (error) {
        console.error('Error fetching enrollment:', error);
      } finally {
        setLoading(false);
      }
    };
    fetchEnrollment();
  }, [getAuthHeaders]);

  if (loading) {
    return (
      <DashboardLayout>
        <div className="flex items-center justify-center h-64">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600"></div>
        </div>
      </DashboardLayout>
    );
  }

  const infoItems = enrollment ? [
    { icon: User, label: 'Nome do Aluno', value: enrollment.student_name },
    { icon: Hash, label: 'Matrícula', value: enrollment.enrollment_number },
    { icon: BookOpen, label: 'Curso', value: enrollment.course },
    { icon: MapPin, label: 'Campus', value: enrollment.campus },
    { icon: Calendar, label: 'Ano de Ingresso', value: enrollment.entry_year },
    { icon: Clock, label: 'Semestre Atual', value: enrollment.semester },
    { icon: FileText, label: 'Período', value: enrollment.period },
  ] : [];

  return (
    <DashboardLayout>
      <div className="fade-in max-w-4xl mx-auto">
        <div className="flex items-center gap-3 mb-6">
          <div className="w-12 h-12 bg-blue-100 rounded-xl flex items-center justify-center">
            <FileText className="h-6 w-6 text-blue-600" />
          </div>
          <div>
            <h1 className="font-heading text-2xl font-bold text-slate-900">Matrícula</h1>
            <p className="text-slate-600">Informações do vínculo acadêmico</p>
          </div>
        </div>

        <Card className="shadow-sm border-slate-100" data-testid="enrollment-card">
          <CardHeader className="pb-4">
            <div className="flex items-center justify-between">
              <CardTitle className="font-heading text-lg">Dados da Matrícula</CardTitle>
              {enrollment && (
                <Badge 
                  className={`${
                    enrollment.status === 'Vinculado' 
                      ? 'bg-green-100 text-green-700 border-green-200' 
                      : 'bg-yellow-100 text-yellow-700 border-yellow-200'
                  }`}
                  data-testid="enrollment-status"
                >
                  {enrollment.status}
                </Badge>
              )}
            </div>
          </CardHeader>
          <CardContent>
            <div className="grid gap-4">
              {infoItems.map((item, index) => {
                const Icon = item.icon;
                return (
                  <React.Fragment key={item.label}>
                    <div className="flex items-center gap-4 py-2">
                      <div className="w-10 h-10 bg-slate-100 rounded-lg flex items-center justify-center flex-shrink-0">
                        <Icon className="h-5 w-5 text-slate-600" />
                      </div>
                      <div className="flex-1">
                        <p className="text-sm text-slate-500">{item.label}</p>
                        <p className="font-medium text-slate-900" data-testid={`enrollment-${item.label.toLowerCase().replace(/ /g, '-')}`}>
                          {item.value}
                        </p>
                      </div>
                    </div>
                    {index < infoItems.length - 1 && <Separator className="bg-slate-100" />}
                  </React.Fragment>
                );
              })}
            </div>
          </CardContent>
        </Card>
      </div>
    </DashboardLayout>
  );
};

export default MatriculaPage;

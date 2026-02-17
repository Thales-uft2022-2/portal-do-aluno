import React, { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import DashboardLayout from '../components/DashboardLayout';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { Badge } from '../components/ui/badge';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../components/ui/table';
import { Clock, MapPin, User } from 'lucide-react';
import axios from 'axios';

const API_URL = process.env.REACT_APP_BACKEND_URL;

const dayOrder = ['Segunda-feira', 'Terça-feira', 'Quarta-feira', 'Quinta-feira', 'Sexta-feira'];

const HorariosPage = () => {
  const { getAuthHeaders } = useAuth();
  const [schedules, setSchedules] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchSchedules = async () => {
      try {
        const response = await axios.get(`${API_URL}/api/schedules`, {
          headers: getAuthHeaders()
        });
        // Sort by day of week
        const sorted = response.data.sort((a, b) => 
          dayOrder.indexOf(a.day) - dayOrder.indexOf(b.day)
        );
        setSchedules(sorted);
      } catch (error) {
        console.error('Error fetching schedules:', error);
      } finally {
        setLoading(false);
      }
    };
    fetchSchedules();
  }, [getAuthHeaders]);

  if (loading) {
    return (
      <DashboardLayout>
        <div className="flex items-center justify-center h-64">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-amber-600"></div>
        </div>
      </DashboardLayout>
    );
  }

  const getDayColor = (day) => {
    const colors = {
      'Segunda-feira': 'bg-blue-100 text-blue-700',
      'Terça-feira': 'bg-green-100 text-green-700',
      'Quarta-feira': 'bg-purple-100 text-purple-700',
      'Quinta-feira': 'bg-orange-100 text-orange-700',
      'Sexta-feira': 'bg-pink-100 text-pink-700',
    };
    return colors[day] || 'bg-slate-100 text-slate-700';
  };

  return (
    <DashboardLayout>
      <div className="fade-in">
        <div className="flex items-center gap-3 mb-6">
          <div className="w-12 h-12 bg-amber-100 rounded-xl flex items-center justify-center">
            <Clock className="h-6 w-6 text-amber-600" />
          </div>
          <div>
            <h1 className="font-heading text-2xl font-bold text-slate-900">Horários</h1>
            <p className="text-slate-600">Grade de horários do semestre atual</p>
          </div>
        </div>

        {/* Desktop Table View */}
        <Card className="shadow-sm border-slate-100 hidden md:block" data-testid="schedules-table">
          <CardContent className="p-0">
            <Table>
              <TableHeader>
                <TableRow className="bg-slate-50">
                  <TableHead className="font-semibold">Dia</TableHead>
                  <TableHead className="font-semibold">Horário</TableHead>
                  <TableHead className="font-semibold">Disciplina</TableHead>
                  <TableHead className="font-semibold">Professor</TableHead>
                  <TableHead className="font-semibold">Sala</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {schedules.map((schedule) => (
                  <TableRow key={schedule.id} className="hover:bg-slate-50" data-testid={`schedule-row-${schedule.id}`}>
                    <TableCell>
                      <Badge variant="outline" className={getDayColor(schedule.day)}>
                        {schedule.day}
                      </Badge>
                    </TableCell>
                    <TableCell className="font-medium">
                      {schedule.start_time} - {schedule.end_time}
                    </TableCell>
                    <TableCell className="font-medium text-slate-900">
                      {schedule.discipline}
                    </TableCell>
                    <TableCell className="text-slate-600">
                      {schedule.professor}
                    </TableCell>
                    <TableCell>
                      <div className="flex items-center gap-1 text-slate-600">
                        <MapPin className="h-4 w-4" />
                        {schedule.room}
                      </div>
                    </TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </CardContent>
        </Card>

        {/* Mobile Card View */}
        <div className="md:hidden space-y-4">
          {schedules.map((schedule) => (
            <Card key={schedule.id} className="shadow-sm border-slate-100" data-testid={`schedule-card-${schedule.id}`}>
              <CardHeader className="pb-2">
                <div className="flex items-center justify-between">
                  <Badge variant="outline" className={getDayColor(schedule.day)}>
                    {schedule.day}
                  </Badge>
                  <span className="text-sm font-medium text-slate-600">
                    {schedule.start_time} - {schedule.end_time}
                  </span>
                </div>
              </CardHeader>
              <CardContent className="pt-2">
                <h3 className="font-semibold text-slate-900 mb-2">{schedule.discipline}</h3>
                <div className="flex items-center gap-4 text-sm text-slate-600">
                  <div className="flex items-center gap-1">
                    <User className="h-4 w-4" />
                    {schedule.professor}
                  </div>
                  <div className="flex items-center gap-1">
                    <MapPin className="h-4 w-4" />
                    {schedule.room}
                  </div>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      </div>
    </DashboardLayout>
  );
};

export default HorariosPage;

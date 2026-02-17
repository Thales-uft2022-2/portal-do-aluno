import React, { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import DashboardLayout from '../components/DashboardLayout';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { Badge } from '../components/ui/badge';
import { Button } from '../components/ui/button';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '../components/ui/table';
import { 
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from '../components/ui/dialog';
import { Briefcase, Plus, FileText, Clock, CheckCircle, XCircle, AlertCircle } from 'lucide-react';
import axios from 'axios';

const API_URL = process.env.REACT_APP_BACKEND_URL;

const ProcessosPage = () => {
  const { getAuthHeaders } = useAuth();
  const [processes, setProcesses] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selectedProcess, setSelectedProcess] = useState(null);

  useEffect(() => {
    const fetchProcesses = async () => {
      try {
        const response = await axios.get(`${API_URL}/api/processes`, {
          headers: getAuthHeaders()
        });
        setProcesses(response.data);
      } catch (error) {
        console.error('Error fetching processes:', error);
      } finally {
        setLoading(false);
      }
    };
    fetchProcesses();
  }, [getAuthHeaders]);

  if (loading) {
    return (
      <DashboardLayout>
        <div className="flex items-center justify-center h-64">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-slate-600"></div>
        </div>
      </DashboardLayout>
    );
  }

  const getStatusConfig = (status) => {
    const configs = {
      'Aberto': { color: 'bg-blue-100 text-blue-700 border-blue-200', icon: Clock },
      'Em Análise': { color: 'bg-yellow-100 text-yellow-700 border-yellow-200', icon: AlertCircle },
      'Deferido': { color: 'bg-green-100 text-green-700 border-green-200', icon: CheckCircle },
      'Indeferido': { color: 'bg-red-100 text-red-700 border-red-200', icon: XCircle },
    };
    return configs[status] || { color: 'bg-slate-100 text-slate-700 border-slate-200', icon: FileText };
  };

  return (
    <DashboardLayout>
      <div className="fade-in">
        <div className="flex items-center justify-between mb-6">
          <div className="flex items-center gap-3">
            <div className="w-12 h-12 bg-slate-100 rounded-xl flex items-center justify-center">
              <Briefcase className="h-6 w-6 text-slate-600" />
            </div>
            <div>
              <h1 className="font-heading text-2xl font-bold text-slate-900">Processos</h1>
              <p className="text-slate-600">Acompanhamento de solicitações e requerimentos</p>
            </div>
          </div>
          <Button className="bg-slate-900 hover:bg-slate-800" data-testid="new-process-button">
            <Plus className="h-4 w-4 mr-2" />
            Novo Processo
          </Button>
        </div>

        {/* Status Summary */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
          {['Aberto', 'Em Análise', 'Deferido', 'Indeferido'].map((status) => {
            const config = getStatusConfig(status);
            const StatusIcon = config.icon;
            const count = processes.filter(p => p.status === status).length;
            return (
              <Card key={status} className="shadow-sm border-slate-100" data-testid={`status-count-${status.toLowerCase().replace(' ', '-')}`}>
                <CardContent className="py-4 flex items-center gap-3">
                  <div className={`w-10 h-10 rounded-lg flex items-center justify-center ${config.color.split(' ')[0]}`}>
                    <StatusIcon className={`h-5 w-5 ${config.color.split(' ')[1]}`} />
                  </div>
                  <div>
                    <p className="text-2xl font-bold text-slate-900">{count}</p>
                    <p className="text-xs text-slate-500">{status}</p>
                  </div>
                </CardContent>
              </Card>
            );
          })}
        </div>

        {/* Desktop Table View */}
        <Card className="shadow-sm border-slate-100 hidden md:block" data-testid="processes-table">
          <CardContent className="p-0">
            <Table>
              <TableHeader>
                <TableRow className="bg-slate-50">
                  <TableHead className="font-semibold">Protocolo</TableHead>
                  <TableHead className="font-semibold">Tipo</TableHead>
                  <TableHead className="font-semibold">Status</TableHead>
                  <TableHead className="font-semibold">Abertura</TableHead>
                  <TableHead className="font-semibold">Atualização</TableHead>
                  <TableHead className="font-semibold">Ações</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {processes.map((process) => {
                  const config = getStatusConfig(process.status);
                  return (
                    <TableRow key={process.id} className="hover:bg-slate-50" data-testid={`process-row-${process.id}`}>
                      <TableCell className="font-mono text-sm font-medium text-slate-900">
                        {process.protocol}
                      </TableCell>
                      <TableCell className="text-slate-700">
                        {process.type}
                      </TableCell>
                      <TableCell>
                        <Badge variant="outline" className={config.color}>
                          {process.status}
                        </Badge>
                      </TableCell>
                      <TableCell className="text-slate-600">
                        {process.created_at}
                      </TableCell>
                      <TableCell className="text-slate-600">
                        {process.updated_at}
                      </TableCell>
                      <TableCell>
                        <Button 
                          variant="ghost" 
                          size="sm" 
                          onClick={() => setSelectedProcess(process)}
                          data-testid={`view-process-${process.id}`}
                        >
                          Ver detalhes
                        </Button>
                      </TableCell>
                    </TableRow>
                  );
                })}
              </TableBody>
            </Table>
          </CardContent>
        </Card>

        {/* Mobile Card View */}
        <div className="md:hidden space-y-4">
          {processes.map((process) => {
            const config = getStatusConfig(process.status);
            const StatusIcon = config.icon;
            return (
              <Card 
                key={process.id} 
                className="shadow-sm border-slate-100 cursor-pointer hover:shadow-md transition-shadow"
                onClick={() => setSelectedProcess(process)}
                data-testid={`process-card-${process.id}`}
              >
                <CardContent className="p-4">
                  <div className="flex items-start justify-between mb-3">
                    <div>
                      <p className="font-mono text-sm font-medium text-slate-900">{process.protocol}</p>
                      <p className="text-sm text-slate-600">{process.type}</p>
                    </div>
                    <Badge variant="outline" className={config.color}>
                      <StatusIcon className="h-3 w-3 mr-1" />
                      {process.status}
                    </Badge>
                  </div>
                  <div className="flex items-center gap-4 text-xs text-slate-500">
                    <span>Abertura: {process.created_at}</span>
                    <span>Atualização: {process.updated_at}</span>
                  </div>
                </CardContent>
              </Card>
            );
          })}
        </div>

        {/* Process Detail Dialog */}
        <Dialog open={!!selectedProcess} onOpenChange={() => setSelectedProcess(null)}>
          <DialogContent className="max-w-lg" data-testid="process-dialog">
            <DialogHeader>
              <DialogTitle className="font-heading text-xl">
                Detalhes do Processo
              </DialogTitle>
            </DialogHeader>
            {selectedProcess && (
              <div className="mt-4 space-y-4">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-slate-500">Protocolo</p>
                    <p className="font-mono font-medium text-slate-900">{selectedProcess.protocol}</p>
                  </div>
                  <Badge variant="outline" className={getStatusConfig(selectedProcess.status).color}>
                    {selectedProcess.status}
                  </Badge>
                </div>
                <div>
                  <p className="text-sm text-slate-500">Tipo de Processo</p>
                  <p className="font-medium text-slate-900">{selectedProcess.type}</p>
                </div>
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <p className="text-sm text-slate-500">Data de Abertura</p>
                    <p className="font-medium text-slate-900">{selectedProcess.created_at}</p>
                  </div>
                  <div>
                    <p className="text-sm text-slate-500">Última Atualização</p>
                    <p className="font-medium text-slate-900">{selectedProcess.updated_at}</p>
                  </div>
                </div>
                <div>
                  <p className="text-sm text-slate-500 mb-1">Descrição</p>
                  <p className="text-slate-700 bg-slate-50 p-3 rounded-lg text-sm">
                    {selectedProcess.description}
                  </p>
                </div>
              </div>
            )}
          </DialogContent>
        </Dialog>
      </div>
    </DashboardLayout>
  );
};

export default ProcessosPage;

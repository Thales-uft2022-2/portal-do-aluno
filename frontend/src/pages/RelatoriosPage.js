import React from 'react';
import DashboardLayout from '../components/DashboardLayout';
import { Card, CardContent } from '../components/ui/card';
import { Button } from '../components/ui/button';
import { 
  BarChart3, 
  FileText, 
  Download, 
  Calendar, 
  GraduationCap, 
  ClipboardList,
  Award,
  BookOpen
} from 'lucide-react';

const reports = [
  {
    id: 'historico',
    title: 'Histórico Escolar',
    description: 'Documento com todas as disciplinas cursadas, notas e situação',
    icon: FileText,
    color: 'text-blue-600',
    bg: 'bg-blue-50',
  },
  {
    id: 'declaracao-matricula',
    title: 'Declaração de Matrícula',
    description: 'Comprovante de vínculo ativo com a instituição',
    icon: ClipboardList,
    color: 'text-green-600',
    bg: 'bg-green-50',
  },
  {
    id: 'grade-curricular',
    title: 'Grade Curricular',
    description: 'Matriz curricular completa do seu curso',
    icon: Calendar,
    color: 'text-purple-600',
    bg: 'bg-purple-50',
  },
  {
    id: 'boletim',
    title: 'Boletim do Semestre',
    description: 'Notas e frequência do semestre atual',
    icon: GraduationCap,
    color: 'text-amber-600',
    bg: 'bg-amber-50',
  },
  {
    id: 'comprovante-conclusao',
    title: 'Comprovante de Conclusão',
    description: 'Disciplinas já concluídas e carga horária',
    icon: Award,
    color: 'text-pink-600',
    bg: 'bg-pink-50',
  },
  {
    id: 'programas-disciplinas',
    title: 'Programas das Disciplinas',
    description: 'Ementas e programas das disciplinas cursadas',
    icon: BookOpen,
    color: 'text-cyan-600',
    bg: 'bg-cyan-50',
  },
];

const RelatoriosPage = () => {
  const handleDownload = (reportId) => {
    // Simula download - em produção isso chamaria a API
    alert(`Download do relatório "${reportId}" iniciado! (Demonstração)`);
  };

  return (
    <DashboardLayout>
      <div className="fade-in">
        <div className="flex items-center gap-3 mb-6">
          <div className="w-12 h-12 bg-emerald-100 rounded-xl flex items-center justify-center">
            <BarChart3 className="h-6 w-6 text-emerald-600" />
          </div>
          <div>
            <h1 className="font-heading text-2xl font-bold text-slate-900">Relatórios</h1>
            <p className="text-slate-600">Documentos e declarações acadêmicas</p>
          </div>
        </div>

        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4" data-testid="reports-grid">
          {reports.map((report) => {
            const Icon = report.icon;
            return (
              <Card 
                key={report.id} 
                className="shadow-sm border-slate-100 hover:shadow-md transition-shadow"
                data-testid={`report-card-${report.id}`}
              >
                <CardContent className="p-5">
                  <div className="flex items-start gap-4">
                    <div className={`w-12 h-12 ${report.bg} rounded-xl flex items-center justify-center flex-shrink-0`}>
                      <Icon className={`h-6 w-6 ${report.color}`} />
                    </div>
                    <div className="flex-1">
                      <h3 className="font-semibold text-slate-900 mb-1">{report.title}</h3>
                      <p className="text-sm text-slate-600 mb-4 line-clamp-2">
                        {report.description}
                      </p>
                      <Button 
                        variant="outline" 
                        size="sm" 
                        className="w-full"
                        onClick={() => handleDownload(report.id)}
                        data-testid={`download-${report.id}`}
                      >
                        <Download className="h-4 w-4 mr-2" />
                        Baixar PDF
                      </Button>
                    </div>
                  </div>
                </CardContent>
              </Card>
            );
          })}
        </div>

        <Card className="mt-6 shadow-sm border-slate-100 bg-blue-50/50" data-testid="reports-info">
          <CardContent className="py-4">
            <div className="flex items-start gap-3">
              <div className="w-8 h-8 bg-blue-100 rounded-full flex items-center justify-center flex-shrink-0">
                <FileText className="h-4 w-4 text-blue-600" />
              </div>
              <div>
                <h4 className="font-medium text-slate-900 mb-1">Informação</h4>
                <p className="text-sm text-slate-600">
                  Os documentos são gerados automaticamente com base nos seus dados acadêmicos. 
                  Para documentos oficiais com assinatura e carimbo, procure a secretaria acadêmica.
                </p>
              </div>
            </div>
          </CardContent>
        </Card>
      </div>
    </DashboardLayout>
  );
};

export default RelatoriosPage;

import React from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import DashboardLayout from '../components/DashboardLayout';
import { Card, CardContent } from '../components/ui/card';
import { 
  FileText, 
  BarChart3, 
  Clock, 
  GraduationCap, 
  MessageSquare, 
  Link, 
  Briefcase 
} from 'lucide-react';

const modules = [
  { 
    id: 'matricula', 
    label: 'MATRÍCULA', 
    icon: FileText, 
    color: 'text-blue-600', 
    bg: 'bg-blue-50',
    hoverBg: 'hover:bg-blue-100',
    path: '/matricula' 
  },
  { 
    id: 'relatorios', 
    label: 'RELATÓRIOS', 
    icon: BarChart3, 
    color: 'text-emerald-600', 
    bg: 'bg-emerald-50',
    hoverBg: 'hover:bg-emerald-100',
    path: '/relatorios' 
  },
  { 
    id: 'horarios', 
    label: 'HORÁRIOS', 
    icon: Clock, 
    color: 'text-amber-600', 
    bg: 'bg-amber-50',
    hoverBg: 'hover:bg-amber-100',
    path: '/horarios' 
  },
  { 
    id: 'notas', 
    label: 'NOTAS', 
    icon: GraduationCap, 
    color: 'text-violet-600', 
    bg: 'bg-violet-50',
    hoverBg: 'hover:bg-violet-100',
    path: '/notas' 
  },
  { 
    id: 'comunicacoes', 
    label: 'COMUNICAÇÕES', 
    icon: MessageSquare, 
    color: 'text-pink-600', 
    bg: 'bg-pink-50',
    hoverBg: 'hover:bg-pink-100',
    path: '/comunicacoes' 
  },
  { 
    id: 'links', 
    label: 'LINKS EXTERNOS', 
    icon: Link, 
    color: 'text-cyan-600', 
    bg: 'bg-cyan-50',
    hoverBg: 'hover:bg-cyan-100',
    path: '/links' 
  },
  { 
    id: 'processos', 
    label: 'PROCESSOS', 
    icon: Briefcase, 
    color: 'text-slate-600', 
    bg: 'bg-slate-100',
    hoverBg: 'hover:bg-slate-200',
    path: '/processos' 
  },
];

const DashboardPage = () => {
  const navigate = useNavigate();
  const { user } = useAuth();

  return (
    <DashboardLayout>
      <div className="fade-in">
        <div className="mb-8">
          <h1 className="font-heading text-2xl font-bold text-slate-900 mb-1">
            Bem-vindo ao Portal
          </h1>
          <p className="text-slate-600">
            Selecione um módulo para acessar suas informações acadêmicas
          </p>
        </div>

        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4 md:gap-6">
          {modules.map((module) => {
            const IconComponent = module.icon;
            return (
              <Card
                key={module.id}
                className={`module-card cursor-pointer border border-slate-100 shadow-sm ${module.hoverBg} transition-all duration-200`}
                onClick={() => navigate(module.path)}
                data-testid={`module-${module.id}`}
              >
                <CardContent className="flex flex-col items-center justify-center p-6 aspect-square">
                  <div className={`w-16 h-16 ${module.bg} rounded-xl flex items-center justify-center mb-4`}>
                    <IconComponent className={`h-8 w-8 ${module.color}`} />
                  </div>
                  <span className="text-sm font-semibold text-slate-700 text-center tracking-wide">
                    {module.label}
                  </span>
                </CardContent>
              </Card>
            );
          })}
        </div>
      </div>
    </DashboardLayout>
  );
};

export default DashboardPage;

import React, { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import DashboardLayout from '../components/DashboardLayout';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { Badge } from '../components/ui/badge';
import { Button } from '../components/ui/button';
import { Link as LinkIcon, ExternalLink, BookOpen, GraduationCap, Utensils, Mail, Search } from 'lucide-react';
import axios from 'axios';

const API_URL = process.env.REACT_APP_BACKEND_URL;

const categoryIcons = {
  'Recursos': BookOpen,
  'Ensino': GraduationCap,
  'Pesquisa': Search,
  'Serviços': Utensils,
  'Comunicação': Mail,
};

const categoryColors = {
  'Recursos': 'bg-blue-100 text-blue-700',
  'Ensino': 'bg-purple-100 text-purple-700',
  'Pesquisa': 'bg-green-100 text-green-700',
  'Serviços': 'bg-orange-100 text-orange-700',
  'Comunicação': 'bg-pink-100 text-pink-700',
};

const LinksPage = () => {
  const { getAuthHeaders } = useAuth();
  const [links, setLinks] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchLinks = async () => {
      try {
        const response = await axios.get(`${API_URL}/api/external-links`, {
          headers: getAuthHeaders()
        });
        setLinks(response.data);
      } catch (error) {
        console.error('Error fetching links:', error);
      } finally {
        setLoading(false);
      }
    };
    fetchLinks();
  }, [getAuthHeaders]);

  if (loading) {
    return (
      <DashboardLayout>
        <div className="flex items-center justify-center h-64">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-cyan-600"></div>
        </div>
      </DashboardLayout>
    );
  }

  // Group links by category
  const groupedLinks = links.reduce((acc, link) => {
    const category = link.category || 'Outros';
    if (!acc[category]) {
      acc[category] = [];
    }
    acc[category].push(link);
    return acc;
  }, {});

  return (
    <DashboardLayout>
      <div className="fade-in">
        <div className="flex items-center gap-3 mb-6">
          <div className="w-12 h-12 bg-cyan-100 rounded-xl flex items-center justify-center">
            <LinkIcon className="h-6 w-6 text-cyan-600" />
          </div>
          <div>
            <h1 className="font-heading text-2xl font-bold text-slate-900">Links Externos</h1>
            <p className="text-slate-600">Acesso rápido a sistemas e recursos</p>
          </div>
        </div>

        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4" data-testid="links-grid">
          {links.map((link) => {
            const CategoryIcon = categoryIcons[link.category] || LinkIcon;
            return (
              <Card 
                key={link.id} 
                className="shadow-sm border-slate-100 hover:shadow-md transition-all group"
                data-testid={`link-card-${link.id}`}
              >
                <CardContent className="p-5">
                  <div className="flex items-start gap-3">
                    <div className={`w-10 h-10 rounded-lg flex items-center justify-center flex-shrink-0 ${
                      categoryColors[link.category] || 'bg-slate-100 text-slate-700'
                    }`}>
                      <CategoryIcon className="h-5 w-5" />
                    </div>
                    <div className="flex-1 min-w-0">
                      <div className="flex items-center justify-between gap-2 mb-1">
                        <h3 className="font-semibold text-slate-900 truncate">{link.title}</h3>
                        <Badge variant="outline" className={`text-xs ${categoryColors[link.category] || ''}`}>
                          {link.category}
                        </Badge>
                      </div>
                      <p className="text-sm text-slate-600 mb-3 line-clamp-2">
                        {link.description}
                      </p>
                      <a
                        href={link.url}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="inline-flex items-center gap-1 text-sm text-cyan-600 hover:text-cyan-700 font-medium group-hover:underline"
                        data-testid={`link-url-${link.id}`}
                      >
                        Acessar
                        <ExternalLink className="h-3 w-3" />
                      </a>
                    </div>
                  </div>
                </CardContent>
              </Card>
            );
          })}
        </div>
      </div>
    </DashboardLayout>
  );
};

export default LinksPage;

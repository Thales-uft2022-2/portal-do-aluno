import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { Input } from '../components/ui/input';
import { Button } from '../components/ui/button';
import { Label } from '../components/ui/label';
import { ScrollArea } from '../components/ui/scroll-area';
import { Megaphone, Lock, User, AlertCircle, GraduationCap } from 'lucide-react';
import axios from 'axios';

const API_URL = process.env.REACT_APP_BACKEND_URL;

const LoginPage = () => {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [news, setNews] = useState([]);
  const { login, user } = useAuth();
  const navigate = useNavigate();

  useEffect(() => {
    if (user) {
      navigate('/dashboard');
    }
  }, [user, navigate]);

  useEffect(() => {
    const fetchNews = async () => {
      try {
        const response = await axios.get(`${API_URL}/api/news`);
        setNews(response.data);
      } catch (error) {
        console.error('Error fetching news:', error);
      }
    };
    fetchNews();
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setIsLoading(true);

    try {
      await login(username, password);
      navigate('/dashboard');
    } catch (err) {
      setError(err.response?.data?.detail || 'Erro ao fazer login. Verifique suas credenciais.');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="login-split min-h-screen">
      {/* Left Section - News */}
      <div className="login-news-section flex flex-col">
        <div className="mb-8">
          <div className="flex items-center gap-3 mb-2">
            <GraduationCap className="h-10 w-10 text-blue-700" />
            <div>
              <h1 className="font-heading text-3xl font-bold text-slate-900 tracking-tight">
                Portal<span className="text-blue-600">do</span>Aluno
              </h1>
              <p className="text-sm text-slate-500 font-medium">UNIVERSIDADE</p>
            </div>
          </div>
        </div>

        <div className="flex-1">
          <div className="flex items-center gap-2 mb-4">
            <Megaphone className="h-5 w-5 text-blue-600" />
            <h2 className="font-heading text-xl font-semibold text-slate-800">Últimas Notícias</h2>
          </div>

          <ScrollArea className="h-[400px] pr-4">
            <div className="space-y-1">
              {news.map((item) => (
                <div
                  key={item.id}
                  data-testid={`news-item-${item.id}`}
                  className="news-item py-4 px-4 -mx-4 border-b border-slate-100 last:border-0 cursor-pointer rounded-lg"
                >
                  <a href={item.link || '#'} className="block">
                    <h3 className="text-blue-700 font-medium hover:text-blue-800 transition-colors mb-1">
                      {item.title}
                    </h3>
                    <p className="text-sm text-slate-500">{item.date}</p>
                  </a>
                </div>
              ))}
            </div>
          </ScrollArea>
        </div>

        <div className="mt-8 pt-6 border-t border-slate-200">
          <p className="text-xs text-slate-400 text-center">
            V.2.0.2024 - Copyright © 2024 Portal do Aluno
          </p>
        </div>
      </div>

      {/* Right Section - Login Form */}
      <div className="login-form-section relative overflow-hidden">
        {/* Background decoration */}
        <div className="absolute inset-0 overflow-hidden">
          <div className="absolute -top-40 -right-40 w-80 h-80 bg-white/5 rounded-full blur-3xl" />
          <div className="absolute -bottom-40 -left-40 w-80 h-80 bg-white/5 rounded-full blur-3xl" />
        </div>

        <Card className="w-full max-w-md glass-card shadow-2xl border-0 relative z-10" data-testid="login-card">
          <CardHeader className="text-center pb-2">
            <div className="mx-auto mb-4 w-16 h-16 bg-blue-600 rounded-full flex items-center justify-center shadow-lg">
              <Lock className="h-8 w-8 text-white" />
            </div>
            <CardTitle className="font-heading text-2xl text-slate-900">Área Restrita</CardTitle>
            <p className="text-slate-600 text-sm mt-1">Acesso ao Portal</p>
          </CardHeader>

          <CardContent className="pt-4">
            <form onSubmit={handleSubmit} className="space-y-5">
              {error && (
                <div className="flex items-center gap-2 p-3 bg-red-50 border border-red-200 rounded-lg text-red-700 text-sm" data-testid="login-error">
                  <AlertCircle className="h-4 w-4 flex-shrink-0" />
                  <span>{error}</span>
                </div>
              )}

              <div className="space-y-2">
                <Label htmlFor="username" className="text-slate-700 font-medium">Usuário:</Label>
                <div className="relative">
                  <User className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
                  <Input
                    id="username"
                    type="text"
                    value={username}
                    onChange={(e) => setUsername(e.target.value)}
                    placeholder="Digite seu usuário"
                    className="pl-10 bg-slate-50 border-slate-200 focus:border-blue-500 focus:ring-blue-500"
                    data-testid="login-username-input"
                    required
                  />
                </div>
              </div>

              <div className="space-y-2">
                <Label htmlFor="password" className="text-slate-700 font-medium">Senha:</Label>
                <div className="relative">
                  <Lock className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-slate-400" />
                  <Input
                    id="password"
                    type="password"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    placeholder="Digite sua senha"
                    className="pl-10 bg-slate-50 border-slate-200 focus:border-blue-500 focus:ring-blue-500"
                    data-testid="login-password-input"
                    required
                  />
                </div>
              </div>

              <div className="text-right">
                <a href="#" className="text-sm text-blue-600 hover:text-blue-700 hover:underline">
                  Esqueci minha senha
                </a>
              </div>

              <Button
                type="submit"
                className="w-full h-11 bg-slate-900 hover:bg-slate-800 text-white font-medium rounded-lg transition-all"
                disabled={isLoading}
                data-testid="login-submit-button"
              >
                {isLoading ? 'Entrando...' : 'Entrar'}
              </Button>

              <div className="text-center pt-2">
                <a href="#" className="text-sm text-blue-600 hover:text-blue-700 hover:underline">
                  Instruções de Acesso
                </a>
              </div>
            </form>

            <div className="mt-6 p-4 bg-blue-50 rounded-lg border border-blue-100">
              <p className="text-xs text-blue-700 font-medium mb-2">Credenciais de demonstração:</p>
              <p className="text-xs text-blue-600">Usuário: <code className="bg-blue-100 px-1 rounded">thales.marques</code></p>
              <p className="text-xs text-blue-600">Senha: <code className="bg-blue-100 px-1 rounded">123456</code></p>
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
};

export default LoginPage;

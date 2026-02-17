import React, { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import DashboardLayout from '../components/DashboardLayout';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { Badge } from '../components/ui/badge';
import { Button } from '../components/ui/button';
import { ScrollArea } from '../components/ui/scroll-area';
import { 
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
} from '../components/ui/dialog';
import { MessageSquare, Mail, MailOpen, Calendar, User, X } from 'lucide-react';
import axios from 'axios';

const API_URL = process.env.REACT_APP_BACKEND_URL;

const ComunicacoesPage = () => {
  const { getAuthHeaders } = useAuth();
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(true);
  const [selectedMessage, setSelectedMessage] = useState(null);

  useEffect(() => {
    const fetchMessages = async () => {
      try {
        const response = await axios.get(`${API_URL}/api/messages`, {
          headers: getAuthHeaders()
        });
        setMessages(response.data);
      } catch (error) {
        console.error('Error fetching messages:', error);
      } finally {
        setLoading(false);
      }
    };
    fetchMessages();
  }, [getAuthHeaders]);

  const handleOpenMessage = async (message) => {
    setSelectedMessage(message);
    
    if (!message.read) {
      try {
        await axios.put(`${API_URL}/api/messages/${message.id}/read`, {}, {
          headers: getAuthHeaders()
        });
        setMessages(messages.map(m => 
          m.id === message.id ? { ...m, read: true } : m
        ));
      } catch (error) {
        console.error('Error marking message as read:', error);
      }
    }
  };

  const unreadCount = messages.filter(m => !m.read).length;

  if (loading) {
    return (
      <DashboardLayout>
        <div className="flex items-center justify-center h-64">
          <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-pink-600"></div>
        </div>
      </DashboardLayout>
    );
  }

  return (
    <DashboardLayout>
      <div className="fade-in">
        <div className="flex items-center gap-3 mb-6">
          <div className="w-12 h-12 bg-pink-100 rounded-xl flex items-center justify-center">
            <MessageSquare className="h-6 w-6 text-pink-600" />
          </div>
          <div className="flex-1">
            <h1 className="font-heading text-2xl font-bold text-slate-900">Comunicações</h1>
            <p className="text-slate-600">Mensagens e avisos da coordenação</p>
          </div>
          {unreadCount > 0 && (
            <Badge className="bg-pink-600 text-white" data-testid="unread-count">
              {unreadCount} não lida{unreadCount > 1 ? 's' : ''}
            </Badge>
          )}
        </div>

        <Card className="shadow-sm border-slate-100" data-testid="messages-list">
          <CardContent className="p-0">
            <ScrollArea className="h-[500px]">
              <div className="divide-y divide-slate-100">
                {messages.map((message) => (
                  <div
                    key={message.id}
                    className={`p-4 cursor-pointer transition-colors hover:bg-slate-50 ${
                      !message.read ? 'bg-pink-50/50' : ''
                    }`}
                    onClick={() => handleOpenMessage(message)}
                    data-testid={`message-item-${message.id}`}
                  >
                    <div className="flex items-start gap-3">
                      <div className={`w-10 h-10 rounded-full flex items-center justify-center flex-shrink-0 ${
                        message.read ? 'bg-slate-100' : 'bg-pink-100'
                      }`}>
                        {message.read ? (
                          <MailOpen className="h-5 w-5 text-slate-500" />
                        ) : (
                          <Mail className="h-5 w-5 text-pink-600" />
                        )}
                      </div>
                      <div className="flex-1 min-w-0">
                        <div className="flex items-center justify-between gap-2 mb-1">
                          <h3 className={`font-medium truncate ${
                            message.read ? 'text-slate-700' : 'text-slate-900'
                          }`}>
                            {message.title}
                          </h3>
                          {!message.read && (
                            <span className="w-2 h-2 bg-pink-500 rounded-full flex-shrink-0"></span>
                          )}
                        </div>
                        <div className="flex items-center gap-3 text-sm text-slate-500">
                          <span className="flex items-center gap-1">
                            <User className="h-3 w-3" />
                            {message.sender}
                          </span>
                          <span className="flex items-center gap-1">
                            <Calendar className="h-3 w-3" />
                            {message.date}
                          </span>
                        </div>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </ScrollArea>
          </CardContent>
        </Card>

        {/* Message Detail Dialog */}
        <Dialog open={!!selectedMessage} onOpenChange={() => setSelectedMessage(null)}>
          <DialogContent className="max-w-lg" data-testid="message-dialog">
            <DialogHeader>
              <DialogTitle className="font-heading text-xl pr-6">
                {selectedMessage?.title}
              </DialogTitle>
            </DialogHeader>
            <div className="mt-4">
              <div className="flex items-center gap-4 text-sm text-slate-500 mb-4 pb-4 border-b">
                <span className="flex items-center gap-1">
                  <User className="h-4 w-4" />
                  {selectedMessage?.sender}
                </span>
                <span className="flex items-center gap-1">
                  <Calendar className="h-4 w-4" />
                  {selectedMessage?.date}
                </span>
              </div>
              <p className="text-slate-700 leading-relaxed">
                {selectedMessage?.content}
              </p>
            </div>
          </DialogContent>
        </Dialog>
      </div>
    </DashboardLayout>
  );
};

export default ComunicacoesPage;

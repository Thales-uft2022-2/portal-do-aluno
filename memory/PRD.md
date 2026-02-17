# Portal do Aluno - PRD

## Problema Original
Criar um Portal do Aluno para apresentação de IHC (Interação Humano-Computador) com as funcionalidades: Matrícula, Relatórios, Horários, Notas, Comunicações, Links Externos e Processos. Design inspirado no Portal da UFT.

## Arquitetura
- **Frontend**: React + Tailwind CSS + Shadcn UI
- **Backend**: FastAPI + Python
- **Database**: MongoDB
- **Auth**: JWT (JSON Web Token)

## User Personas
- Estudantes universitários acessando informações acadêmicas
- Avaliadores/Professores de IHC analisando a interface

## Core Requirements
- [x] Login funcional com autenticação JWT
- [x] Dashboard com 7 módulos
- [x] Visualização de dados de matrícula
- [x] Grade de horários
- [x] Acompanhamento de notas e faltas
- [x] Sistema de comunicações/mensagens
- [x] Links externos organizados por categoria
- [x] Gerenciamento de processos acadêmicos
- [x] Relatórios acadêmicos

## O Que Foi Implementado
**Data: 17/02/2026**
- Página de login com split layout (notícias + formulário)
- Dashboard com 7 módulos em grid responsivo
- Todas as 7 páginas funcionais com dados de exemplo
- Header com informações do aluno e seletor de curso
- Autenticação JWT completa
- API RESTful com endpoints protegidos
- Design moderno com Shadcn UI

## Backlog
### P0 (Crítico)
- Nenhum

### P1 (Importante)
- Download real de PDFs para relatórios
- Criação de novos processos via formulário

### P2 (Nice to have)
- Notificações push
- Dark mode
- Integração com calendário

## Next Tasks
1. Implementar geração real de PDFs para relatórios
2. Adicionar formulário completo para abertura de processos
3. Implementar busca/filtro nas listas

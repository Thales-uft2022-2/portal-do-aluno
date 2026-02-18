# Portal do Aluno - PRD

## Problema Original
Criar um Portal do Aluno para apresentação de IHC (Interação Humano-Computador) com as funcionalidades: Matrícula, Relatórios, Horários, Notas, Comunicações, Links Externos e Processos. Design inspirado no Portal da UFT.

## Arquitetura
- **Frontend**: React + Tailwind CSS + Shadcn UI
- **Backend**: FastAPI + Python
- **Database**: MongoDB (persistente)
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

### Data: 17/02/2026
- Página de login com split layout (notícias + formulário)
- Dashboard com 7 módulos em grid responsivo
- Todas as 7 páginas funcionais com dados de exemplo
- Header com informações do aluno e seletor de curso
- Autenticação JWT completa
- API RESTful com endpoints protegidos
- Design moderno com Shadcn UI

### Data: 18/02/2026
**Melhorias na Página de Matrícula:**
- Nova aba "Solicitar Matrícula" - permite selecionar curso e solicitar disciplinas
- Nova aba "Minhas Solicitações" - visualizar disciplinas solicitadas ativas
- Nova aba "Histórico" - ver histórico completo de todas solicitações
- Nova aba "Todos os Cursos" - listar TODAS as disciplinas de todos os cursos
- Busca e filtro por curso na aba "Todos os Cursos"
- Quadro de horários integrado mostrando disciplinas solicitadas

**Novos Cursos Adicionados - Lote 1 (5 PDFs):**
- Filosofia - 25 disciplinas
- Ciências Contábeis - 46 disciplinas
- Ciências Econômicas - 41 disciplinas
- Enfermagem - 38 disciplinas
- Engenharia Elétrica - 30 disciplinas

**Novos Cursos Adicionados - Lote 2 (5 PDFs):**
- Arquitetura e Urbanismo (Palmas) - 30 disciplinas
- Direito (Arraias) - 27 disciplinas
- Engenharia Ambiental (Palmas) - 50 disciplinas
- Engenharia Civil (Palmas) - 51 disciplinas
- Engenharia de Alimentos (Palmas) - 54 disciplinas

**Total de Disciplinas:** 514 disciplinas em 23 cursos

## Cursos Disponíveis
1. Ciência da Computação
2. Administração - Matutino
3. Administração - Noturno
4. Arquitetura e Urbanismo (Palmas)
5. Ciências Contábeis
6. Ciências Econômicas
7. Direito
8. Direito (Arraias)
9. Enfermagem
10. Engenharia Ambiental
11. Engenharia Ambiental (Palmas)
12. Engenharia Civil
13. Engenharia Civil (Palmas)
14. Engenharia de Alimentos
15. Engenharia de Alimentos (Palmas)
16. Engenharia Elétrica
17. Filosofia
18. Jornalismo
19. Medicina
20. Nutrição
21. Pedagogia
22. Teatro

## Credenciais de Teste
- `thales.marques` / `123456`
- `Dihogo.carneiro` / `1234`
- `iago.arruda` / `12345`

## Backlog

### P0 (Crítico)
- Nenhum

### P1 (Importante)
- Download real de PDFs para relatórios
- Criação de novos processos via formulário
- Página dedicada de Horários com visualização completa

### P2 (Nice to have)
- Notificações push
- Dark mode
- Integração com calendário
- Exportar quadro de horários em PDF/Imagem

## Next Tasks
1. Implementar geração real de PDFs para relatórios
2. Adicionar formulário completo para abertura de processos
3. Página de Horários com grade visual completa
4. Implementar aprovação/rejeição de solicitações de matrícula (admin)

## API Endpoints
- `POST /api/auth/login` - Autenticação
- `GET /api/auth/me` - Dados do usuário logado
- `GET /api/enrollment` - Dados de matrícula
- `GET /api/courses` - Lista de cursos
- `GET /api/disciplines` - Lista de disciplinas (filtro por course_id)
- `GET /api/discipline-requests` - Solicitações do usuário
- `POST /api/discipline-requests` - Criar solicitação
- `DELETE /api/discipline-requests/{id}` - Remover solicitação
- `PUT /api/discipline-requests/{id}/cancel` - Cancelar solicitação
- `GET /api/schedules` - Horários
- `GET /api/grades` - Notas
- `GET /api/messages` - Mensagens
- `GET /api/external-links` - Links externos
- `GET /api/processes` - Processos

## Scripts de Seeding
- `/app/scripts/seed_new_courses.py` - Lote 1 (Filosofia, Contábeis, Econômicas, Enfermagem, Eng. Elétrica)
- `/app/scripts/seed_new_courses_batch2.py` - Lote 2 (Arquitetura, Direito Arraias, Eng. Ambiental, Civil, Alimentos)

# Portal do Aluno - PRD

## Problema Original
Criar um Portal do Aluno para apresentação de IHC com funcionalidades: Matrícula, Relatórios, Horários, Notas, Comunicações, Links Externos e Processos. Design inspirado no Portal da UFT.

## Arquitetura
- **Frontend**: React + Tailwind CSS + Shadcn UI
- **Backend**: FastAPI + Python
- **Database**: MongoDB (persistente)
- **Auth**: JWT

## O Que Foi Implementado

### Data: 18/02/2026
**Total no sistema:** 785 disciplinas em 19 cursos

**Cursos Disponíveis:**
1. Administração (Palmas) - 43 disciplinas
2. Administração - Matutino - 5 disciplinas
3. Administração - Noturno - 5 disciplinas
4. Arquitetura e Urbanismo (Palmas) - 57 disciplinas (ATUALIZADO)
5. Ciência da Computação - 20 disciplinas
6. Ciências Contábeis - 46 disciplinas
7. Ciências Econômicas - 41 disciplinas
8. Direito - 4 disciplinas
9. Direito (Arraias) - 27 disciplinas
10. Enfermagem - 38 disciplinas
11. Engenharia Ambiental - 50 disciplinas
12. Engenharia Civil - 51 disciplinas
13. Engenharia de Alimentos - 54 disciplinas
14. Engenharia Elétrica - 30 disciplinas
15. Filosofia - 25 disciplinas
16. Jornalismo - 45 disciplinas
17. Medicina - 49 disciplinas
18. Nutrição - 50 disciplinas
19. Pedagogia - 15 disciplinas
20. Teatro - 42 disciplinas

**Funcionalidades da Página de Matrícula:**
- Aba "Solicitar Matrícula" - solicitar disciplinas por curso
- Aba "Minhas Solicitações" - ver disciplinas solicitadas
- Aba "Histórico" - histórico completo
- Aba "Todos os Cursos" - 785 disciplinas com busca e filtro

## Credenciais de Teste
- `thales.marques` / `123456`
- `Dihogo.carneiro` / `1234`
- `iago.arruda` / `12345`

## Backlog

### P1 (Importante)
- Download real de PDFs para relatórios
- Formulário para abertura de processos
- Página dedicada de Horários

### P2 (Nice to have)
- Dark mode
- Exportar quadro de horários em PDF

## Scripts de Seeding
- `/app/scripts/seed_new_courses.py` - Lote 1
- `/app/scripts/seed_new_courses_batch2.py` - Lote 2
- `/app/scripts/seed_new_courses_batch3.py` - Lote 3
- `/app/scripts/seed_admin_and_update_arq.py` - Administração + Arquitetura atualizado

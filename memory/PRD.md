# Portal do Aluno - PRD

## Problema Original
Criar um Portal do Aluno para apresentação de IHC (Interação Humano-Computador) com as funcionalidades: Matrícula, Relatórios, Horários, Notas, Comunicações, Links Externos e Processos. Design inspirado no Portal da UFT.

## Arquitetura
- **Frontend**: React + Tailwind CSS + Shadcn UI
- **Backend**: FastAPI + Python
- **Database**: MongoDB (persistente)
- **Auth**: JWT (JSON Web Token)

## O Que Foi Implementado

### Data: 17/02/2026
- Página de login com split layout
- Dashboard com 7 módulos em grid responsivo
- Todas as 7 páginas funcionais
- Autenticação JWT completa

### Data: 18/02/2026
**Melhorias na Página de Matrícula:**
- Aba "Solicitar Matrícula" 
- Aba "Minhas Solicitações"
- Aba "Histórico"
- Aba "Todos os Cursos" - com busca e filtro

**Cursos Adicionados - Total: 715 disciplinas em 28 cursos**

**Lote 1 (PDFs iniciais):**
- Filosofia, Ciências Contábeis, Ciências Econômicas, Enfermagem, Engenharia Elétrica

**Lote 2:**
- Arquitetura e Urbanismo, Direito (Arraias), Engenharia Ambiental, Engenharia Civil, Engenharia de Alimentos

**Lote 3:**
- Teatro (42 disciplinas)
- Pedagogia (15 disciplinas)
- Nutrição (50 disciplinas)
- Medicina (49 disciplinas)
- Jornalismo (45 disciplinas)

## Cursos Disponíveis (28 cursos)
1. Ciência da Computação
2. Administração - Matutino
3. Administração - Noturno
4. Arquitetura e Urbanismo
5. Ciências Contábeis
6. Ciências Econômicas
7. Direito
8. Direito (Arraias)
9. Enfermagem
10. Engenharia Ambiental
11. Engenharia Civil
12. Engenharia de Alimentos
13. Engenharia Elétrica
14. Filosofia
15. Jornalismo
16. Medicina
17. Nutrição
18. Pedagogia
19. Teatro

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
- Notificações push

## Next Tasks
1. Implementar geração real de PDFs para relatórios
2. Formulário completo para abertura de processos
3. Página de Horários com grade visual completa

## Scripts de Seeding
- `/app/scripts/seed_new_courses.py` - Lote 1
- `/app/scripts/seed_new_courses_batch2.py` - Lote 2
- `/app/scripts/seed_new_courses_batch3.py` - Lote 3 (Teatro, Pedagogia, Nutrição, Medicina, Jornalismo)

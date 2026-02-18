#!/usr/bin/env python3
"""
Script to seed disciplines from the 5 new PDF courses:
- Filosofia
- Ciências Contábeis
- Ciências Econômicas
- Enfermagem
- Engenharia Elétrica
"""

import asyncio
import os
import uuid
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

load_dotenv('/app/backend/.env')

mongo_url = os.environ.get('MONGO_URL')
db_name = os.environ.get('DB_NAME')

# Filosofia disciplines
filosofia_disciplines = [
    # 1º Período
    {"name": "Leitura e Produção de Textos Científicos", "code": "TEA102N", "professor": "Profa. Karylleila", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "Sociedade, Cultura e Educação", "code": "FIL106N", "professor": "Prof. Roberto Carvalho", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "Introdução à Filosofia", "code": "FIL104N", "professor": "Prof. Daniel Ramos", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "História da Filosofia Antiga I", "code": "FIL105N", "professor": "Prof. João Francisco", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "História da Arte", "code": "TEA103N", "professor": "Profa. Noeci", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "1"},
    # 2º Período
    {"name": "Estudos Culturais", "code": "TEA202N", "professor": "Prof. Odi Alexander", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "2"},
    {"name": "Antropologia Filosófica", "code": "FIL203N", "professor": "Prof. Leon Farhi", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "2"},
    {"name": "Psicologia do Desenvolvimento e Aprendizagem", "code": "FIL204N", "professor": "Profª Raquel Castilho", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "2"},
    {"name": "Filosofia da Educação", "code": "FIL205N", "professor": "Prof. Jose Soares", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "2"},
    {"name": "História da Filosofia Antiga II", "code": "FIL206N", "professor": "Profa Juliana Santana", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "2"},
    # 3º Período
    {"name": "Hermenêutica", "code": "FIL302N", "professor": "Profa. Aline Aquino", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "LIBRAS", "code": "FIL303N", "professor": "Prof. Venícios", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "Arte Brasileira", "code": "5TEAL011", "professor": "Profa. Noeci", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "Laboratório de Produção de Material Didático I", "code": "FIL305N", "professor": "Profa. Elizângela Mattos", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "História da Filosofia Medieval", "code": "FIL306N", "professor": "Prof. José Soares", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "3"},
    # 4º Período
    {"name": "Filosofia e Psicanálise (Optativa)", "code": "FIL401N", "professor": "Prof. Carlos Rosa", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "4"},
    {"name": "História da Filosofia Moderna I", "code": "FIL406N", "professor": "Profa. Elizângela Mattos", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "4"},
    {"name": "Lógica", "code": "FIL404N", "professor": "Prof. Eduardo Simões", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "4"},
    {"name": "Ética I", "code": "FIL405N", "professor": "Prof. Daniel Ramos", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "4"},
    {"name": "Laboratório de Produção de Material Didático II", "code": "FIL407N", "professor": "Prof. Valdete Boni", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "4"},
    # 5º Período
    {"name": "Didática e Formação de Professores", "code": "FIL502N", "professor": "Profa. Raquel Castilho", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Teoria do Conhecimento", "code": "FIL503N", "professor": "Prof. João Francisco", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Ontologia", "code": "FIL504N", "professor": "Prof. Leon Fahri", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "História da Filosofia Moderna II", "code": "FIL505N", "professor": "Prof. Pedro Gomes", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Fundamentos e Metodologia do Ensino de Filosofia", "code": "FIL506N", "professor": "Prof. Aline Aquino", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "5"},
    # 6º Período
    {"name": "História da Filosofia Contemporânea I", "code": "FIL606N", "professor": "Prof. Fabio Duarte", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "6"},
    {"name": "Estágio Supervisionado I", "code": "FIL603N", "professor": "Prof. Paulo Sérgio", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "6"},
    {"name": "Política e Gestão da Educação Brasileira", "code": "FIL604N", "professor": "Prof. Roberto Carvalho", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "6"},
    {"name": "Estética", "code": "FIL605N", "professor": "Profa. Juliana Santana", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "6"},
    {"name": "Filosofia da Linguagem", "code": "FIL602N", "professor": "Prof. Luan Reborêdo", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "6"},
    # 7º Período
    {"name": "Filosofia Política I", "code": "FIL701N", "professor": "Prof. Luan Reboredo", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "TCC I", "code": "FIL706N", "professor": "Prof. Pedro Gomes", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Estágio Supervisionado II", "code": "FIL704N", "professor": "Prof. Paulo Sérgio", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Ética II", "code": "FIL705N", "professor": "Prof. Fábio Duarte", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "História da Filosofia Contemporânea II", "code": "FIL702N", "professor": "Prof. Leandro Freiberg", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "7"},
    # 8º Período
    {"name": "Filosofia da Ciência", "code": "FIL802N", "professor": "Prof. Eduardo Simões", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "8"},
    {"name": "TCC II", "code": "FIL803N", "professor": "Prof. Leandro Freiberg", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "8"},
    {"name": "Estágio Supervisionado III", "code": "FIL804N", "professor": "Prof. Valdete Boni", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "8"},
    {"name": "Filosofia Política II", "code": "FIL805N", "professor": "Prof. Carlos Rosa", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "8"},
    {"name": "Educação e Tecnologias Contemporâneas", "code": "TEA406N", "professor": "Profa. Maria Ecilene", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "8"},
    # Optativa
    {"name": "Filosofia do Feminismo (Optativa)", "code": "FIL901N", "professor": "Profa. Elizângela Mattos", "schedule_day": "Sábado", "schedule_time": "08:00-11:40", "period": "OPT"},
]

# Ciências Contábeis disciplines
contabeis_disciplines = [
    # 1º Período
    {"name": "Matemática Financeira Aplicada a Ciências Contábeis", "code": "5CON101", "professor": "Prof. Mario", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "Contabilidade Básica - Turma A", "code": "5CON102A", "professor": "Profa. Janaina", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "Português Instrumental", "code": "5CON103", "professor": "Prof. Paulo", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "Noções Gerais do Estudo do Direito", "code": "5CON104", "professor": "Profa. Ana", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "Contabilidade Básica - Turma B", "code": "5CON102B", "professor": "Profa. Janaina", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "Sociologia das Organizações", "code": "5CON105", "professor": "Prof. José", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "Economia Mercados Globalizados", "code": "5CON106", "professor": "Prof. Claudemir", "schedule_day": "Sábado", "schedule_time": "08:00-11:40", "period": "1"},
    # 2º Período
    {"name": "Tópicos de Administração", "code": "5CON201", "professor": "Prof. Claudemir", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "2"},
    {"name": "Direito Trabalhista Previdenciário", "code": "5CON202", "professor": "Profa. Ana", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "2"},
    {"name": "Contabilidade Empresarial", "code": "5CON203", "professor": "Profa. Luciana", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "2"},
    {"name": "Metodologia Científica Aplicada a Contabilidade", "code": "5CON204", "professor": "Prof. José", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "2"},
    {"name": "Estatística I", "code": "5CON205", "professor": "Prof. Mario", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "2"},
    {"name": "Direito Empresarial Societário", "code": "5CON206", "professor": "Prof. Andre", "schedule_day": "Sábado", "schedule_time": "08:00-11:40", "period": "2"},
    # 3º Período
    {"name": "Estatística II", "code": "5CON301", "professor": "Prof. Kedson", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "Introdução à Teoria da Contabilidade", "code": "5CON302", "professor": "Prof. Valtuir", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "Demonstrações Contábeis", "code": "5CON303", "professor": "Prof. Carlos", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "Finanças Mercado de Capitais", "code": "5CON304", "professor": "Prof. Claudemir", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "Direito Tributário", "code": "5CON305", "professor": "Prof. Andre", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "Ação Curricular de Extensão I", "code": "5CON306", "professor": "Prof. José", "schedule_day": "Sábado", "schedule_time": "08:00-11:40", "period": "3"},
    # 4º Período
    {"name": "Contabilidade de Custos", "code": "5CON401", "professor": "Prof. Adriano", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "4"},
    {"name": "Orçamento Público", "code": "5CON402", "professor": "Prof. Ramon", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "4"},
    {"name": "Prática Estágio Contábil I", "code": "5CON403", "professor": "Prof. Valtuir", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "4"},
    {"name": "Relatórios Corporativos", "code": "5CON404", "professor": "Prof. Gabriel", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "4"},
    {"name": "Análise de Dados", "code": "5CON405", "professor": "Prof. Fernando", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "4"},
    {"name": "Ação Curricular de Extensão II", "code": "5CON406", "professor": "Profa. Marli", "schedule_day": "Sábado", "schedule_time": "08:00-11:40", "period": "4"},
    # 5º Período
    {"name": "Planejamento Estratégico e Orçamento Empresarial", "code": "5CON501", "professor": "Profa. Ivonete", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Gestão de Custos", "code": "5CON502", "professor": "Prof. Jeova", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Contabilidade Avançada", "code": "5CON503", "professor": "Profa. Ingrid", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Contabilidade Aplicada ao Setor Público I", "code": "5CON504", "professor": "Prof. Jonatas", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Análise Econômica Financeira", "code": "5CON505", "professor": "Profa. Ingrid", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "5"},
    # 6º Período
    {"name": "Prática Estágio Contábil II", "code": "5CON601", "professor": "Prof. Carlos", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "6"},
    {"name": "Contabilidade Social Ambiental", "code": "5CON602", "professor": "Profa. Marli", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "6"},
    {"name": "Auditoria Contábil I", "code": "5CON603", "professor": "Prof. Vilmar", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "6"},
    {"name": "Contabilidade Gestão do Agronegócios", "code": "5CON604", "professor": "Prof. Vilmar", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "6"},
    {"name": "Contabilidade Aplicada ao Setor Público II", "code": "5CON605", "professor": "Prof. Jonatas", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "6"},
    # 7º Período
    {"name": "Tópicos Especiais de Contabilidade", "code": "5CON701", "professor": "Profa. Luciana", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Auditoria Contábil II", "code": "5CON702", "professor": "Prof. Vilmar", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Trabalho de Conclusão de Curso I", "code": "5CON703", "professor": "Profa. Janaina", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Prática Estágio Contábil III", "code": "5CON704", "professor": "Prof. Jeova", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Estágio I", "code": "5CON705", "professor": "Prof. Ramon", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "period": "7"},
    # 8º Período
    {"name": "Estágio II", "code": "5CON801", "professor": "Prof. Carlos", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Trabalho de Conclusão de Curso II", "code": "5CON802", "professor": "Profa. Janaina", "schedule_day": "Sábado", "schedule_time": "14:00-17:40", "period": "8"},
    # Optativas
    {"name": "Contabilidade Tributária (Optativa)", "code": "5CON901", "professor": "Prof. Adriano", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "OPT"},
    {"name": "Perícia e Arbitragem (Optativa)", "code": "5CON902", "professor": "Profa. Marli", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "OPT"},
    {"name": "Controladoria (Optativa)", "code": "5CON903", "professor": "Profa. Luciana", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "OPT"},
    {"name": "Contabilidade Gerencial (Optativa)", "code": "5CON904", "professor": "Profa. Ivonete", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "OPT"},
]

# Ciências Econômicas disciplines
economicas_disciplines = [
    # 1º Período
    {"name": "Introdução ao Pensamento Econômico", "code": "5ECO101", "professor": "Prof. Rafael Almeida", "schedule_day": "Segunda-feira", "schedule_time": "19:00-20:40", "period": "1"},
    {"name": "Introdução às Ciências Sociais", "code": "5ECO102", "professor": "Profa. Mônica Aparecida", "schedule_day": "Terça-feira", "schedule_time": "19:00-20:40", "period": "1"},
    {"name": "Cálculo Diferencial e Integral I", "code": "5ECO103", "professor": "Prof. Andrés Barraza", "schedule_day": "Quarta-feira", "schedule_time": "19:00-20:40", "period": "1"},
    {"name": "Introdução à Economia A", "code": "5ECO104", "professor": "Prof. Francisco Sousa", "schedule_day": "Quinta-feira", "schedule_time": "19:00-20:40", "period": "1"},
    {"name": "Metodologia Científica", "code": "5ECO105", "professor": "Profa. Mônica Aparecida", "schedule_day": "Sexta-feira", "schedule_time": "19:00-20:40", "period": "1"},
    # 2º Período
    {"name": "Economia Matemática", "code": "5ECO201", "professor": "Prof. Fernando Sérgio", "schedule_day": "Terça-feira", "schedule_time": "19:00-20:40", "period": "2"},
    {"name": "Cálculo Diferencial e Integral II", "code": "5ECO202", "professor": "Prof. Andrés Barraza", "schedule_day": "Terça-feira", "schedule_time": "21:00-22:40", "period": "2"},
    {"name": "Introdução à Contabilidade", "code": "5ECO203", "professor": "Prof. Francisco Sousa", "schedule_day": "Quarta-feira", "schedule_time": "21:00-22:40", "period": "2"},
    {"name": "Contabilidade Nacional", "code": "5ECO204", "professor": "Prof. Eder Lucinda", "schedule_day": "Quinta-feira", "schedule_time": "21:00-22:40", "period": "2"},
    {"name": "Instituições de Direito", "code": "5ECO205", "professor": "Profa. Camila Matos", "schedule_day": "Sexta-feira", "schedule_time": "21:00-22:40", "period": "2"},
    # 3º Período
    {"name": "Economia Brasileira I", "code": "5ECO301", "professor": "Prof. Célio Silva", "schedule_day": "Quarta-feira", "schedule_time": "19:00-20:40", "period": "3"},
    {"name": "Teoria Macroeconômica I", "code": "5ECO302", "professor": "Profa. Railene Veloso", "schedule_day": "Quinta-feira", "schedule_time": "19:00-20:40", "period": "3"},
    {"name": "Teoria Microeconômica I", "code": "5ECO303", "professor": "Prof. Eder Lucinda", "schedule_day": "Sexta-feira", "schedule_time": "19:00-20:40", "period": "3"},
    {"name": "Estatística", "code": "5ECO304", "professor": "Prof. Claudomiro Moura", "schedule_day": "Segunda-feira", "schedule_time": "19:00-20:40", "period": "3"},
    {"name": "História Econômica Geral", "code": "5ECO305", "professor": "Prof. Célio Alcântara", "schedule_day": "Segunda-feira", "schedule_time": "19:00-20:40", "period": "3"},
    # 4º Período
    {"name": "Economia Política I", "code": "5ECO401", "professor": "Prof. Fernando Jorge", "schedule_day": "Segunda-feira", "schedule_time": "19:00-20:40", "period": "4"},
    {"name": "Economia Política II", "code": "5ECO402", "professor": "Prof. Fernando Jorge", "schedule_day": "Terça-feira", "schedule_time": "21:00-22:40", "period": "4"},
    {"name": "Economia Brasileira II", "code": "5ECO403", "professor": "Profa. Railene Veloso", "schedule_day": "Quarta-feira", "schedule_time": "21:00-22:40", "period": "4"},
    {"name": "Teoria Macroeconômica II", "code": "5ECO404", "professor": "Profa. Gisele Paiva", "schedule_day": "Quinta-feira", "schedule_time": "21:00-22:40", "period": "4"},
    {"name": "Teoria Microeconômica II", "code": "5ECO405", "professor": "Prof. Wilians Santos", "schedule_day": "Sexta-feira", "schedule_time": "21:00-22:40", "period": "4"},
    # 5º Período
    {"name": "Econometria I", "code": "5ECO501", "professor": "Prof. Marcleiton Morais", "schedule_day": "Segunda-feira", "schedule_time": "19:00-20:40", "period": "5"},
    {"name": "Economia Monetária", "code": "5ECO502", "professor": "Prof. Wilians Santos", "schedule_day": "Terça-feira", "schedule_time": "19:00-20:40", "period": "5"},
    {"name": "Economia Brasileira Contemporânea", "code": "5ECO503", "professor": "Profa. Aline Nasche", "schedule_day": "Quarta-feira", "schedule_time": "19:00-20:40", "period": "5"},
    {"name": "Teoria Macroeconômica III", "code": "5ECO504", "professor": "Profa. Verônica Lameira", "schedule_day": "Quinta-feira", "schedule_time": "19:00-20:40", "period": "5"},
    {"name": "Teoria Microeconômica III", "code": "5ECO505", "professor": "Prof. Marcleiton Morais", "schedule_day": "Sexta-feira", "schedule_time": "19:00-20:40", "period": "5"},
    # 6º Período
    {"name": "Econometria II", "code": "5ECO601", "professor": "Prof. Fernando Sergio", "schedule_day": "Segunda-feira", "schedule_time": "19:00-20:40", "period": "6"},
    {"name": "Introdução à Administração", "code": "5ECO602", "professor": "Profa. Railene Veloso", "schedule_day": "Terça-feira", "schedule_time": "21:00-22:40", "period": "6"},
    {"name": "Economia Regional e Urbana", "code": "5ECO603", "professor": "Prof. Nilton Marques", "schedule_day": "Quarta-feira", "schedule_time": "21:00-22:40", "period": "6"},
    {"name": "Avaliação de Investimento", "code": "5ECO604", "professor": "Prof. Marcos Dozza", "schedule_day": "Quinta-feira", "schedule_time": "21:00-22:40", "period": "6"},
    {"name": "Pensamento Econômico Contemporâneo", "code": "5ECO605", "professor": "Prof. Rafael Almeida", "schedule_day": "Sexta-feira", "schedule_time": "21:00-22:40", "period": "6"},
    # 7º Período
    {"name": "Economia da Agricultura", "code": "5ECO701", "professor": "Profa. Keile Beraldo", "schedule_day": "Segunda-feira", "schedule_time": "19:00-20:40", "period": "7"},
    {"name": "Elaboração e Análise de Projetos", "code": "5ECO702", "professor": "Prof. Francisco Sousa", "schedule_day": "Terça-feira", "schedule_time": "19:00-20:40", "period": "7"},
    {"name": "Economia do Setor Público", "code": "5ECO703", "professor": "Profa. Ana Lúcia", "schedule_day": "Quarta-feira", "schedule_time": "19:00-20:40", "period": "7"},
    {"name": "TCC I", "code": "5ECO704", "professor": "Profa. Aline Nasche", "schedule_day": "Quinta-feira", "schedule_time": "19:00-20:40", "period": "7"},
    {"name": "Política e Planejamento Econômico", "code": "5ECO705", "professor": "Profa. Juliana Melo", "schedule_day": "Sexta-feira", "schedule_time": "19:00-20:40", "period": "7"},
    # 8º Período
    {"name": "Mercados Financeiros e de Capitais", "code": "5ECO801", "professor": "Prof. Marcos Dozza", "schedule_day": "Segunda-feira", "schedule_time": "19:00-20:40", "period": "8"},
    {"name": "Tópicos Especiais em Métodos Computacionais", "code": "5ECO802", "professor": "Prof. Claudomiro Moura", "schedule_day": "Terça-feira", "schedule_time": "21:00-22:40", "period": "8"},
    {"name": "Economia Internacional", "code": "5ECO803", "professor": "Profa. Verônica Lameira", "schedule_day": "Quarta-feira", "schedule_time": "21:00-22:40", "period": "8"},
    {"name": "Desenvolvimento Sócio-Econômico", "code": "5ECO804", "professor": "Profa. Juliana Melo", "schedule_day": "Quinta-feira", "schedule_time": "21:00-22:40", "period": "8"},
    {"name": "Economia do Meio Ambiente", "code": "5ECO805", "professor": "Profa. Gisele Paiva", "schedule_day": "Sexta-feira", "schedule_time": "21:00-22:40", "period": "8"},
    {"name": "Economia Comportamental", "code": "5ECO806", "professor": "Prof. Fernando Sérgio", "schedule_day": "Segunda-feira", "schedule_time": "19:00-20:40", "period": "8"},
]

# Enfermagem disciplines
enfermagem_disciplines = [
    # 1º Período
    {"name": "Bioquímica Básica", "code": "5ENF101", "professor": "Profa. Daniele Seipel", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "Ciências Sociais e Políticas de Saúde", "code": "5ENF102", "professor": "Profa. Ana Edith", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "Biologia Celular, Tecidual e do Desenvolvimento", "code": "5ENF103", "professor": "Prof. Fábio", "schedule_day": "Quarta-feira", "schedule_time": "10:00-11:40", "period": "1"},
    {"name": "Introdução às Ações Curriculares de Extensão", "code": "5ENF104", "professor": "Profa. Eliane Marques", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "Construção do Pensamento das Profissões da Saúde", "code": "5ENF105", "professor": "Profa. Julliany Dias", "schedule_day": "Sexta-feira", "schedule_time": "10:00-11:50", "period": "1"},
    {"name": "História da Enfermagem", "code": "5ENF106", "professor": "Profa. Maria Conceição", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "1"},
    {"name": "Anatomia Humana", "code": "5ENF107", "professor": "Profa. Tainá", "schedule_day": "Quarta-feira", "schedule_time": "14:00-17:40", "period": "1"},
    # 2º Período
    {"name": "Fisiologia", "code": "5ENF201", "professor": "Profa. Daniele Seipel", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Imunologia", "code": "5ENF202", "professor": "Profa. Áurea Welter", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Educação Popular em Saúde", "code": "5ENF203", "professor": "Profa. Reijane", "schedule_day": "Segunda-feira", "schedule_time": "10:00-11:40", "period": "2"},
    {"name": "Psicologia e Saberes Coletivos", "code": "5ENF204", "professor": "Profa. Marta", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Epidemiologia e Bioestatística Aplicada", "code": "5ENF205", "professor": "Prof. Gerley", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "2"},
    {"name": "Genética e Biologia Molecular", "code": "5ENF206", "professor": "Profa. Ana Kleiber", "schedule_day": "Terça-feira", "schedule_time": "14:00-16:00", "period": "2"},
    {"name": "Saúde Comunitária e Integralidade da Assistência", "code": "5ENF207", "professor": "Profa. Thayza Miranda", "schedule_day": "Quinta-feira", "schedule_time": "14:00-17:40", "period": "2"},
    # 3º Período
    {"name": "Parasitologia", "code": "5ENF301", "professor": "Profa. Áurea Welter", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Patologia Geral", "code": "5ENF302", "professor": "Profa. Ana Kleiber", "schedule_day": "Terça-feira", "schedule_time": "08:00-09:50", "period": "3"},
    {"name": "Gestão Ambiental em Saúde", "code": "5ENF303", "professor": "Prof. Gerley", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Metodologia Científica", "code": "5ENF304", "professor": "Profa. Eliane Marques", "schedule_day": "Quarta-feira", "schedule_time": "10:00-11:40", "period": "3"},
    {"name": "Componente Curricular de Extensão I", "code": "5ENF305", "professor": "Prof. Gerley", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Farmacologia", "code": "5ENF306", "professor": "Prof. Guilherme", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Microbiologia Geral", "code": "5ENF307", "professor": "Profa. Cláudia", "schedule_day": "Segunda-feira", "schedule_time": "13:00-17:40", "period": "3"},
    # 4º Período
    {"name": "Fundamentos de Enfermagem", "code": "5ENF401", "professor": "Prof. Fernando", "schedule_day": "Segunda-feira", "schedule_time": "08:00-17:40", "period": "4"},
    {"name": "Componente Curricular de Extensão II", "code": "5ENF402", "professor": "Profa. Guiomar", "schedule_day": "Quinta-feira", "schedule_time": "08:00-17:40", "period": "4"},
    {"name": "TCC I", "code": "5ENF403", "professor": "Profa. Eliane Marques", "schedule_day": "Sexta-feira", "schedule_time": "08:00-09:40", "period": "4"},
    # 5º Período
    {"name": "Assistência de Enfermagem à Mulher, Criança e Adolescente", "code": "5ENF501", "professor": "Profa. Christine", "schedule_day": "Segunda-feira", "schedule_time": "08:00-17:40", "period": "5"},
    {"name": "Ação Curricular de Extensão - Práticas Integrativas", "code": "5ENF502", "professor": "Profa. Ana Edith", "schedule_day": "Sexta-feira", "schedule_time": "08:00-12:30", "period": "5"},
    # 6º Período
    {"name": "Assistência de Enfermagem na Saúde Coletiva", "code": "5ENF601", "professor": "Profa. Juliana Bertho", "schedule_day": "Segunda-feira", "schedule_time": "08:00-17:40", "period": "6"},
    {"name": "Componente Curricular de Extensão III", "code": "5ENF602", "professor": "Profa. Mirian", "schedule_day": "Terça-feira", "schedule_time": "08:00-12:30", "period": "6"},
    # 7º Período
    {"name": "Assistência de Enfermagem à Saúde do Adulto e Idoso", "code": "5ENF701", "professor": "Prof. Domingos", "schedule_day": "Segunda-feira", "schedule_time": "08:00-17:40", "period": "7"},
    {"name": "Componente Curricular de Extensão IV", "code": "5ENF702", "professor": "Profa. Jessica", "schedule_day": "Sexta-feira", "schedule_time": "08:00-12:30", "period": "7"},
    # 8º Período
    {"name": "Internato Rural Integrado", "code": "5ENF801", "professor": "Profa. Thayza", "schedule_day": "Segunda-feira", "schedule_time": "07:00-18:00", "period": "8"},
    {"name": "Estágio Supervisionado na Atenção Básica", "code": "5ENF802", "professor": "Profa. Angela", "schedule_day": "Terça-feira", "schedule_time": "07:00-18:00", "period": "8"},
    {"name": "Estágio Supervisionado em Práticas Educativas", "code": "5ENF803", "professor": "Profa. Ana Edith", "schedule_day": "Quarta-feira", "schedule_time": "07:00-18:00", "period": "8"},
    {"name": "TCC II", "code": "5ENF804", "professor": "Profa. Eliane Marques", "schedule_day": "Sexta-feira", "schedule_time": "10:00-11:40", "period": "8"},
    # 9º Período
    {"name": "Estágio Supervisionado em UTI", "code": "5ENF901", "professor": "Profa. Julliany", "schedule_day": "Segunda-feira", "schedule_time": "07:00-18:00", "period": "9"},
    {"name": "Estágio Supervisionado em Gerenciamento da Alta Complexidade", "code": "5ENF902", "professor": "Profa. Giselle", "schedule_day": "Terça-feira", "schedule_time": "07:00-18:00", "period": "9"},
    {"name": "Estágio Supervisionado nas Especialidades", "code": "5ENF903", "professor": "Profa. Angela", "schedule_day": "Quarta-feira", "schedule_time": "07:00-18:00", "period": "9"},
    # Optativa
    {"name": "Leitura e Interpretação de Exames (Optativa)", "code": "5ENF904", "professor": "Profa. Áurea", "schedule_day": "Quarta-feira", "schedule_time": "14:50-17:40", "period": "OPT"},
]

# Engenharia Elétrica disciplines
eng_eletrica_disciplines = [
    # 1º Período
    {"name": "Ciências do Ambiente", "code": "5EEL101", "professor": "Profª. Viviane", "schedule_day": "Segunda-feira", "schedule_time": "08:00-09:40", "period": "1"},
    {"name": "Química", "code": "5EEL102", "professor": "Profª. Viviane", "schedule_day": "Segunda-feira", "schedule_time": "10:00-11:40", "period": "1"},
    {"name": "Introdução à Engenharia Elétrica", "code": "5EEL103", "professor": "Prof. Alex", "schedule_day": "Segunda-feira", "schedule_time": "14:00-15:40", "period": "1"},
    {"name": "Metodologia Científica", "code": "5EEL104", "professor": "Prof. Albanisa", "schedule_day": "Segunda-feira", "schedule_time": "16:00-17:40", "period": "1"},
    {"name": "Física I", "code": "5EEL105", "professor": "Prof. Heverton", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "Cálculo Diferencial e Integral I", "code": "5EEL106", "professor": "Prof. Élis", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "period": "1"},
    {"name": "Geometria Analítica", "code": "5EEL107", "professor": "Prof. Paulo Vitoriano", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "Desenho Técnico Universal Assistido por Computador", "code": "5EEL108", "professor": "Prof. Arimateia", "schedule_day": "Quarta-feira", "schedule_time": "14:00-17:40", "period": "1"},
    # 2º Período
    {"name": "Linguagem de Programação e Algoritmos", "code": "5EEL201", "professor": "Prof. Alex", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Física II", "code": "5EEL202", "professor": "Prof. Civil", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "2"},
    {"name": "Álgebra Linear", "code": "5EEL203", "professor": "Prof. Paulo Vitoriano", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Cálculo Diferencial e Integral II", "code": "5EEL204", "professor": "Prof. Élis", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "period": "2"},
    {"name": "Estatística e Probabilidade", "code": "5EEL205", "professor": "Profª. Viviane", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Introdução às Práticas Extensionistas", "code": "5EEL206", "professor": "Profª Gisele", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Materiais Elétricos e Ciência dos Materiais", "code": "5EEL207", "professor": "Prof. Humberto", "schedule_day": "Quinta-feira", "schedule_time": "16:00-17:40", "period": "2"},
    # 3º Período
    {"name": "Cálculo Diferencial e Integral III", "code": "5EEL301", "professor": "Profª. Marilene", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Fenômenos de Transporte", "code": "5EEL302", "professor": "Prof. Salmo", "schedule_day": "Quarta-feira", "schedule_time": "10:00-11:40", "period": "3"},
    {"name": "Física III", "code": "5EEL303", "professor": "Prof. Washington", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Práticas Extensionistas I", "code": "5EEL304", "professor": "Prof Heverton", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Administração, Economia e Empreendedorismo", "code": "5EEL305", "professor": "Prof. Arimateia", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "3"},
    {"name": "Princípios Experimentais de Física", "code": "5EEL306", "professor": "Prof. Heverton", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "period": "3"},
    {"name": "Circuitos Lógicos", "code": "5EEL307", "professor": "Prof. Humberto", "schedule_day": "Quinta-feira", "schedule_time": "16:00-17:40", "period": "3"},
    # 4º Período
    {"name": "Eletromagnetismo I", "code": "5EEL401", "professor": "Prof. Gobira", "schedule_day": "Segunda-feira", "schedule_time": "10:00-11:40", "period": "4"},
    {"name": "Cálculo Numérico", "code": "5EEL402", "professor": "Prof. Washington", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "4"},
    {"name": "Circuitos Elétricos I", "code": "5EEL403", "professor": "Prof. Jadiel", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "period": "4"},
    {"name": "Cálculo Diferencial e Integral IV", "code": "5EEL404", "professor": "Profª. Marilene", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Eletrônica Digital", "code": "5EEL405", "professor": "Prof. Eliel", "schedule_day": "Quinta-feira", "schedule_time": "14:00-17:40", "period": "4"},
    {"name": "Laboratório de Eletromagnetismo", "code": "5EEL406", "professor": "Prof. Washington", "schedule_day": "Sexta-feira", "schedule_time": "16:00-17:40", "period": "4"},
    {"name": "Redes Neurais (Optativa)", "code": "5EEL407", "professor": "Prof. Alex", "schedule_day": "Terça-feira", "schedule_time": "19:00-20:40", "period": "4"},
    # 5º Período
    {"name": "Eletromagnetismo II", "code": "5EEL501", "professor": "Prof. Gobira", "schedule_day": "Segunda-feira", "schedule_time": "08:00-09:40", "period": "5"},
    {"name": "Circuitos Elétricos II (Prática)", "code": "5EEL502", "professor": "Prof. Adelicio", "schedule_day": "Segunda-feira", "schedule_time": "10:00-11:40", "period": "5"},
    {"name": "Arquitetura de Computadores", "code": "5EEL503", "professor": "Prof. Maxwell", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "5"},
    {"name": "Circuitos Elétricos II", "code": "5EEL504", "professor": "Prof. Sergio", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "5"},
    {"name": "Princípios de Comunicações", "code": "5EEL505", "professor": "Prof. Eliel", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "period": "5"},
    {"name": "Eletrônica Analógica (Prática)", "code": "5EEL506", "professor": "Profª. Ivan", "schedule_day": "Quarta-feira", "schedule_time": "14:00-15:40", "period": "5"},
    {"name": "Eletrônica Analógica", "code": "5EEL507", "professor": "Prof. Jadiel", "schedule_day": "Quinta-feira", "schedule_time": "14:00-17:40", "period": "5"},
    {"name": "Medidas e Instrumentação Eletrônica", "code": "5EEL508", "professor": "Profª. Albanisa", "schedule_day": "Sexta-feira", "schedule_time": "14:00-17:40", "period": "5"},
    # 6º Período
    {"name": "Ondas Eletromagnéticas", "code": "5EEL601", "professor": "Prof. Descardeci", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "6"},
    {"name": "Sinais e Sistemas", "code": "5EEL602", "professor": "Prof. Maxwell", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "period": "6"},
    {"name": "Instalações Elétricas Prediais", "code": "5EEL603", "professor": "Profª. Gisele", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Conversão de Energia", "code": "5EEL604", "professor": "Profª. Stefani", "schedule_day": "Quinta-feira", "schedule_time": "14:00-17:40", "period": "6"},
    {"name": "Princípios de Controle Linear", "code": "5EEL605", "professor": "Profª. Priscila", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Eletrônica de Potência", "code": "5EEL606", "professor": "Profª. Priscila", "schedule_day": "Sexta-feira", "schedule_time": "14:00-17:40", "period": "6"},
    # 7º Período
    {"name": "Máquinas Elétricas I", "code": "5EEL701", "professor": "Prof. Paulo Roberto", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "7"},
    {"name": "Processamento Digital de Sinais", "code": "5EEL702", "professor": "Prof. Ivan", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Antenas e Propagação", "code": "5EEL703", "professor": "Prof. Descardeci", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "period": "7"},
    {"name": "Projeto de Transmissão e Distribuição de Energia", "code": "5EEL704", "professor": "Profª Stefani", "schedule_day": "Quarta-feira", "schedule_time": "14:00-17:40", "period": "7"},
    {"name": "Micro-Ondas", "code": "5EEL705", "professor": "Profª. Kathy", "schedule_day": "Quinta-feira", "schedule_time": "14:00-17:40", "period": "7"},
    {"name": "Instalações Elétricas Industriais", "code": "5EEL706", "professor": "Prof. Murilo", "schedule_day": "Sexta-feira", "schedule_time": "14:00-17:40", "period": "7"},
    # 8º Período
    {"name": "Proteção de Sistemas Elétricos", "code": "5EEL801", "professor": "Prof. Adelicio", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "8"},
    {"name": "Eficiência Energética (Optativa)", "code": "5EEL802", "professor": "Prof. Murilo", "schedule_day": "Segunda-feira", "schedule_time": "19:00-20:40", "period": "8"},
    {"name": "Máquinas Elétricas II", "code": "5EEL803", "professor": "Prof. Paulo Roberto", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "period": "8"},
    {"name": "Comandos e Acionamentos Industriais", "code": "5EEL804", "professor": "Prof. Adelicio", "schedule_day": "Terça-feira", "schedule_time": "19:00-20:40", "period": "8"},
    {"name": "Sistemas Elétricos de Potência", "code": "5EEL805", "professor": "Prof. Sergio Rivera", "schedule_day": "Quarta-feira", "schedule_time": "14:00-17:40", "period": "8"},
    {"name": "Sistemas Fotovoltaicos", "code": "5EEL806", "professor": "Prof. Murilo", "schedule_day": "Quarta-feira", "schedule_time": "19:00-20:40", "period": "8"},
    {"name": "Sistemas de Potência", "code": "5EEL807", "professor": "Prof. Ivan", "schedule_day": "Quinta-feira", "schedule_time": "16:00-17:40", "period": "8"},
    {"name": "Projeto de Rádio Enlace", "code": "5EEL808", "professor": "Prof. Humberto", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "8"},
    {"name": "Sistemas de Comunicação Óptica", "code": "5EEL809", "professor": "Profa. Albanisa", "schedule_day": "Sexta-feira", "schedule_time": "19:00-20:40", "period": "8"},
    # 9º Período
    {"name": "Engenharia e Segurança do Trabalho", "code": "5EEL901", "professor": "Prof. José de Arimatéia", "schedule_day": "Segunda-feira", "schedule_time": "08:00-09:40", "period": "9"},
    {"name": "Práticas Extensionistas II", "code": "5EEL902", "professor": "Prof. Jadiel", "schedule_day": "Sexta-feira", "schedule_time": "08:00-17:40", "period": "9"},
    {"name": "TCC I", "code": "5EEL903", "professor": "Profª. Gisele", "schedule_day": "Sexta-feira", "schedule_time": "14:00-17:40", "period": "9"},
    {"name": "Instrumentação baseada em Microcontroladores (Optativa)", "code": "5EEL904", "professor": "Prof. Maxwell", "schedule_day": "Segunda-feira", "schedule_time": "19:00-20:40", "period": "9"},
    # 10º Período
    {"name": "Práticas Extensionistas III", "code": "5EELA01", "professor": "Prof. Ivan", "schedule_day": "Sexta-feira", "schedule_time": "08:00-17:40", "period": "10"},
    {"name": "TCC II", "code": "5EELA02", "professor": "Prof. Sérgio R.", "schedule_day": "Sábado", "schedule_time": "08:00-11:40", "period": "10"},
]


async def seed_disciplines():
    client = AsyncIOMotorClient(mongo_url)
    db = client[db_name]
    
    # Course ID mappings
    course_map = {
        "fil": filosofia_disciplines,
        "cont": contabeis_disciplines,
        "eco": economicas_disciplines,
        "enf": enfermagem_disciplines,
        "eng-ele": eng_eletrica_disciplines,
    }
    
    total_added = 0
    
    for course_id, disciplines_list in course_map.items():
        # Check existing disciplines for this course
        existing = await db.disciplines.count_documents({"course_id": course_id})
        
        if existing > 0:
            print(f"Course {course_id} already has {existing} disciplines. Skipping...")
            continue
        
        disciplines_to_add = []
        for i, d in enumerate(disciplines_list):
            disciplines_to_add.append({
                "id": str(uuid.uuid4()),
                "code": d.get("code", f"{course_id.upper()}{i+100}"),
                "name": d["name"],
                "course_id": course_id,
                "credits": 4,
                "workload": 60,
                "professor": d["professor"],
                "schedule_day": d["schedule_day"],
                "schedule_time": d["schedule_time"],
                "room": f"Sala {i+1}",
                "turma": f"T. {d.get('period', '1')}",
                "spots": 40,
                "enrolled": 25 + (i % 15)
            })
        
        if disciplines_to_add:
            await db.disciplines.insert_many(disciplines_to_add)
            print(f"Added {len(disciplines_to_add)} disciplines for {course_id}")
            total_added += len(disciplines_to_add)
    
    print(f"\nTotal disciplines added: {total_added}")
    client.close()


if __name__ == "__main__":
    asyncio.run(seed_disciplines())

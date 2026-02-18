#!/usr/bin/env python3
"""
Script to seed disciplines from 5 new PDF courses:
- Arquitetura - Palmas
- Direito - Arraias
- Engenharia Ambiental - Palmas
- Engenharia Civil - Palmas
- Engenharia de Alimentos - Palmas
"""

import asyncio
import os
import uuid
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

load_dotenv('/app/backend/.env')

mongo_url = os.environ.get('MONGO_URL')
db_name = os.environ.get('DB_NAME')

# Arquitetura - Palmas
arquitetura_disciplines = [
    {"name": "Sistemas Estruturais", "code": "ARQ101", "professor": "Prof. Thiago", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "Desenho de Arquitetura", "code": "ARQ102", "professor": "Profa. Fernanda / Profa. Marcieli", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "1"},
    {"name": "Desenho e Plástica", "code": "ARQ103", "professor": "Prof. Tom Reis / Profa. Marcieli", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "2"},
    {"name": "História e Crítica da Arq. e da Cidade no Brasil Moderno e Contemp.", "code": "ARQ201", "professor": "Profa. Patrícia", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Fundamentos de Análise Estrutural", "code": "ARQ202", "professor": "Prof. Dênis", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "period": "3"},
    {"name": "Estudos Elementares em Urbanismo", "code": "ARQ203", "professor": "Profa. Olivia", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "4"},
    {"name": "História da Arte (Optativa)", "code": "ARQ301", "professor": "Profa. Marina", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "5"},
    {"name": "Infraestrutura Urbana", "code": "ARQ302", "professor": "Profa. Germana", "schedule_day": "Quarta-feira", "schedule_time": "14:00-17:40", "period": "5"},
    {"name": "Projeto de Concreto Armado", "code": "ARQ303", "professor": "Prof. Thiago", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Transporte Urbano e Regional", "code": "ARQ401", "professor": "Profa. Betty", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Projeto de Arquitetura 5 - Turma B", "code": "ARQ402", "professor": "Prof. Beto", "schedule_day": "Quinta-feira", "schedule_time": "14:00-17:40", "period": "8"},
    {"name": "F.M.E.R.M (Optativa)", "code": "ARQ403", "professor": "Profa. Betty", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "8"},
    {"name": "Estudos Elementares em Arquitetura", "code": "ARQ501", "professor": "Prof. Antônio", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "História e Crítica da Arq. e da Cidade no Brasil Colônia", "code": "ARQ502", "professor": "Prof. Luiz Otávio", "schedule_day": "Sexta-feira", "schedule_time": "14:00-17:40", "period": "3"},
    {"name": "Conforto Ambiental 2", "code": "ARQ503", "professor": "Profa. Mariela", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "Materiais de Construção", "code": "ARQ601", "professor": "Prof. Dênis", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Conforto Ambiental 1", "code": "ARQ602", "professor": "Profa. Marcieli", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "3"},
    {"name": "Introdução ao Projeto Urbano", "code": "ARQ603", "professor": "Profa. Lucimara / Profa. Giuliana", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Planejamento Urbano e Regional", "code": "ARQ701", "professor": "Profa. Bia", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "7"},
    {"name": "Ação Curricular de Extensão 2", "code": "ARQ702", "professor": "Prof. Eber", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "period": "7"},
    {"name": "Projeto Urbano 2", "code": "ARQ703", "professor": "Profa. Olivia / Profa. Giuliana", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "8"},
    {"name": "Concepção e Modelagem", "code": "ARQ801", "professor": "Prof. Eber", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "História Crítica da Arq. na Antiguidade Clássica", "code": "ARQ802", "professor": "Prof. Luiz Otávio", "schedule_day": "Quarta-feira", "schedule_time": "14:00-17:40", "period": "4"},
    {"name": "Instalações Prediais Elétricas", "code": "ARQ803", "professor": "Prof. Rodrigo", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Projeto de Arquitetura 1 - Turma B", "code": "ARQ901", "professor": "Prof. Antônio", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Projeto de Arquitetura 4 - Turma A", "code": "ARQ902", "professor": "Profa. Regina", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "9"},
    {"name": "Teoria e História da Preservação Urb. e Arquitetônica", "code": "ARQ903", "professor": "Prof. Edis", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "period": "8"},
    {"name": "Projeto de Arquitetura 2", "code": "ARQ904", "professor": "Prof. Pedro / Profa. Luiza", "schedule_day": "Quarta-feira", "schedule_time": "14:00-17:40", "period": "5"},
    {"name": "Estética, Arquitetura, Arte e Política", "code": "ARQ905", "professor": "Profa. Fernanda", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Arquitetura da Paisagem", "code": "ARQ906", "professor": "Prof. José Marcelo", "schedule_day": "Quinta-feira", "schedule_time": "14:00-17:40", "period": "5"},
]

# Direito - Arraias
direito_disciplines = [
    {"name": "Teoria do Direito", "code": "2DIR010", "professor": "Prof. João Martins", "schedule_day": "Segunda-feira", "schedule_time": "18:50-20:30", "period": "1"},
    {"name": "Sociologia Geral e Jurídica", "code": "2DIR003", "professor": "Prof. Benjamim Brum", "schedule_day": "Terça-feira", "schedule_time": "18:50-20:30", "period": "1"},
    {"name": "História do Direito", "code": "2DIR001", "professor": "Profa. Adrielle Betina", "schedule_day": "Quarta-feira", "schedule_time": "18:50-20:30", "period": "1"},
    {"name": "Ciência Política e Teoria Geral do Estado", "code": "2DIR002", "professor": "Profa. Lorena Varão", "schedule_day": "Quinta-feira", "schedule_time": "18:50-20:30", "period": "1"},
    {"name": "Metodologia do Trabalho Científico", "code": "2DIR006", "professor": "Profa. Adrielle Betina", "schedule_day": "Sexta-feira", "schedule_time": "18:50-20:30", "period": "1"},
    {"name": "Direito Penal I - Teoria da Norma e do Crime", "code": "2DIR026", "professor": "Prof. Emerson Ramos", "schedule_day": "Segunda-feira", "schedule_time": "18:50-20:30", "period": "3"},
    {"name": "Direito Constitucional I", "code": "2DIR015", "professor": "Prof. João Martins", "schedule_day": "Terça-feira", "schedule_time": "18:50-20:30", "period": "3"},
    {"name": "Teoria Geral do Processo", "code": "2DIR036", "professor": "Prof. Ricardo Martins", "schedule_day": "Quarta-feira", "schedule_time": "18:50-20:30", "period": "3"},
    {"name": "Direito Civil I - Parte Geral", "code": "2DIR020", "professor": "Prof. Benjamim Brum", "schedule_day": "Quinta-feira", "schedule_time": "18:50-20:30", "period": "3"},
    {"name": "Antropologia Jurídica", "code": "2DIR004", "professor": "Prof. Benjamim Brum", "schedule_day": "Sexta-feira", "schedule_time": "18:50-20:30", "period": "3"},
    {"name": "Direito Processual Civil II", "code": "2DIR038", "professor": "Prof. Ricardo Martins", "schedule_day": "Segunda-feira", "schedule_time": "18:50-20:30", "period": "5"},
    {"name": "Direito Penal III - Crimes em Espécie", "code": "2DIR028", "professor": "Prof. Felipe Milhomem", "schedule_day": "Terça-feira", "schedule_time": "18:50-20:30", "period": "5"},
    {"name": "Direito Civil III - Contratos", "code": "2DIR022", "professor": "Prof. Almir Hoffmann", "schedule_day": "Quarta-feira", "schedule_time": "18:50-20:30", "period": "5"},
    {"name": "Direito Administrativo I", "code": "2DIR017", "professor": "Prof. Pedro Cuco", "schedule_day": "Quinta-feira", "schedule_time": "18:50-20:30", "period": "5"},
    {"name": "Acesso à Justiça e Meios Alternativos de Resolução de Conflitos", "code": "2DIR035", "professor": "Profa. Carolina Azevedo", "schedule_day": "Sexta-feira", "schedule_time": "18:50-20:30", "period": "5"},
    {"name": "Direito Penal I - Ação Penal, Procedimentos e Recursos", "code": "2DIR040", "professor": "Profa. Luiza Mello", "schedule_day": "Segunda-feira", "schedule_time": "18:50-20:30", "period": "7"},
    {"name": "Laboratórios de Práticas Jurídica III", "code": "2DIR046", "professor": "Prof. Almir Hoffmann", "schedule_day": "Terça-feira", "schedule_time": "18:50-20:30", "period": "7"},
    {"name": "Direito do Trabalho", "code": "2DIR030", "professor": "Prof. Kaique Martine", "schedule_day": "Sexta-feira", "schedule_time": "18:50-20:30", "period": "7"},
    {"name": "Práticas Jurídicas Supervisionadas IV", "code": "2DIR051", "professor": "Prof. Kaique Martine", "schedule_day": "Quarta-feira", "schedule_time": "14:00-17:40", "period": "9"},
    {"name": "Direito Tributário", "code": "2DIR019", "professor": "Prof. Luciano Abade", "schedule_day": "Quarta-feira", "schedule_time": "18:50-20:30", "period": "9"},
    {"name": "Direito Socioambiental", "code": "2DIR032", "professor": "Profa. Lorena Varão", "schedule_day": "Sexta-feira", "schedule_time": "18:50-20:30", "period": "9"},
    {"name": "Redação de Monografia Jurídica", "code": "2DIR054", "professor": "Prof. João Martins", "schedule_day": "Sábado", "schedule_time": "14:00-17:40", "period": "9"},
    {"name": "Direito e Igualdade Racial (Optativa)", "code": "2DIR070", "professor": "Prof. Felipe Milhomem", "schedule_day": "Segunda-feira", "schedule_time": "14:50-16:20", "period": "OPT"},
    {"name": "Direito Processual Constitucional (Optativa)", "code": "2DIR058", "professor": "Prof. Almir Hoffmann", "schedule_day": "Quinta-feira", "schedule_time": "08:00-09:40", "period": "OPT"},
    {"name": "Direito Indigenista (Optativa)", "code": "2DIR059", "professor": "Profa. Lorena Varão", "schedule_day": "Quinta-feira", "schedule_time": "14:50-16:20", "period": "OPT"},
    {"name": "Processo e Técnica Legislativa (Optativa)", "code": "2DIR090", "professor": "Prof. Pedro Cuco", "schedule_day": "Sexta-feira", "schedule_time": "14:50-16:20", "period": "OPT"},
    {"name": "Direito Cibernético (Optativa)", "code": "2DIR066", "professor": "Prof. Felipe Milhomem", "schedule_day": "Segunda-feira", "schedule_time": "18:50-20:30", "period": "OPT"},
]

# Engenharia Ambiental - Palmas
eng_ambiental_disciplines = [
    {"name": "Introdução à Extensão", "code": "EAMB101", "professor": "Prof. Márcio", "schedule_day": "Segunda-feira", "schedule_time": "08:00-09:40", "period": "1"},
    {"name": "Geologia", "code": "EAMB102", "professor": "Profa. Rose", "schedule_day": "Terça-feira", "schedule_time": "08:00-10:50", "period": "1"},
    {"name": "Química Geral", "code": "EAMB103", "professor": "Profa. Elisandra", "schedule_day": "Quarta-feira", "schedule_time": "08:00-10:50", "period": "1"},
    {"name": "Biologia", "code": "EAMB104", "professor": "Prof. Waldesse", "schedule_day": "Quinta-feira", "schedule_time": "08:00-10:50", "period": "1"},
    {"name": "Metodologia Científica", "code": "EAMB105", "professor": "Prof. Márcio", "schedule_day": "Segunda-feira", "schedule_time": "10:00-11:40", "period": "1"},
    {"name": "Cálculo Diferencial e Integral I", "code": "EAMB106", "professor": "Prof. Joelson", "schedule_day": "Quinta-feira", "schedule_time": "14:00-17:40", "period": "1"},
    {"name": "Física I", "code": "EAMB107", "professor": "Prof. José", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "1"},
    {"name": "Desenho Técnico", "code": "EAMB108", "professor": "Prof. Eduardo", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "period": "1"},
    {"name": "Física II", "code": "EAMB201", "professor": "Prof. José", "schedule_day": "Segunda-feira", "schedule_time": "08:00-10:50", "period": "2"},
    {"name": "Química Analítica", "code": "EAMB202", "professor": "Profa. Elisandra", "schedule_day": "Terça-feira", "schedule_time": "08:00-10:50", "period": "2"},
    {"name": "Geomorfologia", "code": "EAMB203", "professor": "Profa. Rose", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Ecologia", "code": "EAMB204", "professor": "Prof. Thiago", "schedule_day": "Quinta-feira", "schedule_time": "08:50-11:40", "period": "2"},
    {"name": "Mecânica da Engenharia", "code": "EAMB205", "professor": "Prof. Joel", "schedule_day": "Terça-feira", "schedule_time": "14:00-16:50", "period": "2"},
    {"name": "Probabilidade e Estatística", "code": "EAMB206", "professor": "Prof. Erich", "schedule_day": "Quinta-feira", "schedule_time": "14:00-17:40", "period": "2"},
    {"name": "Cálculo Diferencial e Integral II", "code": "EAMB207", "professor": "Prof. Joelson", "schedule_day": "Sexta-feira", "schedule_time": "14:00-17:40", "period": "2"},
    {"name": "Solos", "code": "EAMB301", "professor": "Prof. Não Definido", "schedule_day": "Segunda-feira", "schedule_time": "08:00-10:50", "period": "3"},
    {"name": "Topografia", "code": "EAMB302", "professor": "Prof. Eduardo", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Fenômenos de Transporte", "code": "EAMB303", "professor": "Prof. Joel", "schedule_day": "Quarta-feira", "schedule_time": "08:00-10:50", "period": "3"},
    {"name": "Caracterização Ambiental", "code": "EAMB304", "professor": "Profa. Vanessa", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Cálculo Diferencial e Integral III", "code": "EAMB305", "professor": "Prof. Joelson", "schedule_day": "Sexta-feira", "schedule_time": "08:00-10:50", "period": "3"},
    {"name": "Resistência dos Materiais", "code": "EAMB401", "professor": "Prof. Joel", "schedule_day": "Segunda-feira", "schedule_time": "08:00-10:50", "period": "4"},
    {"name": "Microbiologia Ambiental", "code": "EAMB402", "professor": "Profa. Paula", "schedule_day": "Quarta-feira", "schedule_time": "08:00-10:50", "period": "4"},
    {"name": "Métodos Numéricos", "code": "EAMB403", "professor": "Prof. Márcio", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Hidráulica", "code": "EAMB404", "professor": "Prof. Thiago", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Sensoriamento Remoto", "code": "EAMB405", "professor": "Prof. Ricardo", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Meteorologia e Climatologia", "code": "EAMB501", "professor": "Profa. Girlene", "schedule_day": "Sexta-feira", "schedule_time": "08:00-10:50", "period": "5"},
    {"name": "Geotecnia Ambiental", "code": "EAMB502", "professor": "Profa. Rose", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "5"},
    {"name": "Poluição Ambiental", "code": "EAMB503", "professor": "Prof. Thiago", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "5"},
    {"name": "Caracterização Socioambiental dos Territórios", "code": "EAMB504", "professor": "Prof. Lucio", "schedule_day": "Quarta-feira", "schedule_time": "14:00-17:40", "period": "5"},
    {"name": "Geoprocessamento", "code": "EAMB505", "professor": "Prof. Ricardo", "schedule_day": "Terça-feira", "schedule_time": "19:00-21:50", "period": "5"},
    {"name": "Saúde e Vigilância Ambiental", "code": "EAMB601", "professor": "Profa. Paula", "schedule_day": "Terça-feira", "schedule_time": "08:00-10:50", "period": "6"},
    {"name": "Controle e Monitoramento Ambiental", "code": "EAMB602", "professor": "Prof. Emerson", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Hidrologia", "code": "EAMB603", "professor": "Profa. Girlene", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Manejo e Conservação dos Recursos Naturais", "code": "EAMB604", "professor": "Prof. Não Definido", "schedule_day": "Segunda-feira", "schedule_time": "14:00-16:50", "period": "6"},
    {"name": "Processos e Operações Unitárias", "code": "EAMB605", "professor": "Prof. Sérgio", "schedule_day": "Terça-feira", "schedule_time": "14:00-16:50", "period": "6"},
    {"name": "Educação Ambiental", "code": "EAMB606", "professor": "Prof. Lucio", "schedule_day": "Quinta-feira", "schedule_time": "14:00-16:50", "period": "6"},
    {"name": "Administração e Empreendedorismo", "code": "EAMB701", "professor": "Profa. Joan", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "7"},
    {"name": "Recursos Energéticos", "code": "EAMB702", "professor": "Profa. Solange", "schedule_day": "Quarta-feira", "schedule_time": "08:00-10:50", "period": "7"},
    {"name": "Economia Ambiental", "code": "EAMB703", "professor": "Prof. Fernan", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "7"},
    {"name": "Tratamento de Efluentes", "code": "EAMB704", "professor": "Profa. Daniella", "schedule_day": "Terça-feira", "schedule_time": "14:00-16:50", "period": "7"},
    {"name": "Avaliação de Impactos Ambientais", "code": "EAMB705", "professor": "Profa. Polliana", "schedule_day": "Quinta-feira", "schedule_time": "14:00-16:50", "period": "7"},
    {"name": "Drenagem Urbana", "code": "EAMB706", "professor": "Prof. Thiago", "schedule_day": "Sexta-feira", "schedule_time": "14:00-16:50", "period": "7"},
    {"name": "Recuperação e Reabilitação Ambiental", "code": "EAMB801", "professor": "Profa. Vanessa", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Planejamento Ambiental", "code": "EAMB802", "professor": "Prof. Erich", "schedule_day": "Terça-feira", "schedule_time": "08:50-11:40", "period": "8"},
    {"name": "Direito Ambiental", "code": "EAMB803", "professor": "Prof. Aurélio", "schedule_day": "Quarta-feira", "schedule_time": "08:50-11:40", "period": "8"},
    {"name": "Projeto de Sistemas de Abastecimento e Tratamento de Água", "code": "EAMB804", "professor": "Prof. Sérgio", "schedule_day": "Quinta-feira", "schedule_time": "14:00-17:40", "period": "8"},
    {"name": "Gestão dos Recursos Hídricos", "code": "EAMB805", "professor": "Prof. Fernan", "schedule_day": "Sexta-feira", "schedule_time": "14:00-17:40", "period": "8"},
    {"name": "TCC I", "code": "EAMB901", "professor": "Prof. Waldesse", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "9"},
    {"name": "Licenciamento Ambiental", "code": "EAMB902", "professor": "Profa. Polliana", "schedule_day": "Quarta-feira", "schedule_time": "08:00-10:50", "period": "9"},
    {"name": "Projeto de Gestão dos Resíduos Sólidos", "code": "EAMB903", "professor": "Prof. Aurélio", "schedule_day": "Quinta-feira", "schedule_time": "14:00-16:50", "period": "9"},
]

# Engenharia Civil - Palmas
eng_civil_disciplines = [
    {"name": "Introdução a Engenharia Civil", "code": "ECIV101", "professor": "Profa. Ana Lívia", "schedule_day": "Segunda-feira", "schedule_time": "08:00-09:40", "period": "1"},
    {"name": "Tópicos de Matemática Básica", "code": "ECIV102", "professor": "Prof. Gilmar", "schedule_day": "Terça-feira", "schedule_time": "08:00-09:40", "period": "1"},
    {"name": "Cálculo Diferencial e Integral I", "code": "ECIV103", "professor": "Prof. Gilmar", "schedule_day": "Quarta-feira", "schedule_time": "08:00-09:40", "period": "1"},
    {"name": "Desenho Técnico e Geometria Descritiva", "code": "ECIV104", "professor": "Profa. Maria Dilma", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "Química Geral e Experimental", "code": "ECIV105", "professor": "Prof. Adão", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "Metodologia Científica e Tecnológica", "code": "ECIV106", "professor": "Prof. Não Definido", "schedule_day": "Segunda-feira", "schedule_time": "10:00-11:40", "period": "1"},
    {"name": "Álgebra Linear e Geometria Analítica", "code": "ECIV107", "professor": "Prof. Elton", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "1"},
    {"name": "Introdução à Prática Extensionista", "code": "ECIV108", "professor": "Prof. Adão", "schedule_day": "Quarta-feira", "schedule_time": "14:00-17:40", "period": "1"},
    {"name": "Física I", "code": "ECIV201", "professor": "Prof. Salmo", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Desenho Assistido por Computador", "code": "ECIV202", "professor": "Profa. Valéria", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Probabilidade e Estatística", "code": "ECIV203", "professor": "Prof. Gilmar", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Linguagem de Programação e Algoritmos", "code": "ECIV204", "professor": "Prof. Daniel", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "2"},
    {"name": "Ciências do Ambiente e Sustentabilidade", "code": "ECIV205", "professor": "Prof. Danilo", "schedule_day": "Terça-feira", "schedule_time": "14:00-15:40", "period": "2"},
    {"name": "Cálculo Diferencial e Integral II", "code": "ECIV206", "professor": "Prof. Christian", "schedule_day": "Quarta-feira", "schedule_time": "14:00-17:40", "period": "2"},
    {"name": "Geologia de Engenharia", "code": "ECIV207", "professor": "Prof. Fernando", "schedule_day": "Terça-feira", "schedule_time": "16:00-17:40", "period": "2"},
    {"name": "Ciências dos Materiais na Construção Civil", "code": "ECIV301", "professor": "Prof. Gabriel", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Cálculo Diferencial e Integral III", "code": "ECIV302", "professor": "Prof. Christian", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Fenômeno dos Transportes", "code": "ECIV303", "professor": "Prof. Salmo", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Topografia Geral", "code": "ECIV304", "professor": "Profa. Roberta", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Administração, Economia e Empreendedorismo", "code": "ECIV305", "professor": "Prof. Ana Lívia", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "3"},
    {"name": "Prática Extensionista I", "code": "ECIV306", "professor": "Profa. Pâmela / Maria Dilma", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "period": "3"},
    {"name": "Física II", "code": "ECIV307", "professor": "Prof. Elton", "schedule_day": "Quinta-feira", "schedule_time": "14:00-17:40", "period": "3"},
    {"name": "Lab. de Materiais na Construção Civil", "code": "ECIV401", "professor": "Prof. Gabriel", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Princípios Experimentais de Física", "code": "ECIV402", "professor": "Prof. Heverton", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Equações Diferenciais Aplicadas", "code": "ECIV403", "professor": "Prof. Gilmar", "schedule_day": "Terça-feira", "schedule_time": "08:00-09:40", "period": "4"},
    {"name": "Projeto de Arquitetura", "code": "ECIV404", "professor": "Profa. Marielle", "schedule_day": "Quarta-feira", "schedule_time": "08:00-17:40", "period": "4"},
    {"name": "Física III", "code": "ECIV405", "professor": "Prof. Washington", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Hidráulica Aplicada", "code": "ECIV406", "professor": "Prof. Daniel Bezerra", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Estruturas Isostáticas", "code": "ECIV407", "professor": "Prof. Rafael", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "4"},
    {"name": "Tecnologia das Construções de Edifício I", "code": "ECIV501", "professor": "Profa. Maria Carolina", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "5"},
    {"name": "Hidrologia Aplicada", "code": "ECIV502", "professor": "Prof. Danilo", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "5"},
    {"name": "Mecânica dos Solos I", "code": "ECIV503", "professor": "Prof. Bruno Lobo", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "5"},
    {"name": "Planejamento Urbano de Transportes", "code": "ECIV504", "professor": "Prof. Não Definido", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "5"},
    {"name": "Resistência dos Materiais I", "code": "ECIV505", "professor": "Profa. Pâmela", "schedule_day": "Quinta-feira", "schedule_time": "14:00-17:40", "period": "5"},
    {"name": "Instalações Elétricas Prediais", "code": "ECIV506", "professor": "Prof. Antônio Carlos", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Tecnologia do Concreto", "code": "ECIV601", "professor": "Prof. Fábio", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Tecnologia das Construções de Edifício II", "code": "ECIV602", "professor": "Profa. Maria Carolina", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "6"},
    {"name": "Mecânica dos Solos II", "code": "ECIV603", "professor": "Prof. Marcus Vinícius", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "period": "6"},
    {"name": "Resistência dos Materiais II", "code": "ECIV604", "professor": "Profa. Enicléia", "schedule_day": "Quarta-feira", "schedule_time": "14:00-17:40", "period": "6"},
    {"name": "Instalações Hidráulicas Prediais", "code": "ECIV605", "professor": "Profa. Ana Lívia", "schedule_day": "Sexta-feira", "schedule_time": "14:00-17:40", "period": "6"},
    {"name": "Estruturas Hiperestáticas", "code": "ECIV606", "professor": "Prof. Rafael", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "6"},
    {"name": "Sistema de Esgoto Sanitário", "code": "ECIV701", "professor": "Profa. Tatiana", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "7"},
    {"name": "Estruturas de Concreto Armado I", "code": "ECIV702", "professor": "Prof. Roldão", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "7"},
    {"name": "Estruturas Metálicas e de Madeira", "code": "ECIV703", "professor": "Prof. Bruno Carrilho", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "7"},
    {"name": "Projeto Geométrico de Vias", "code": "ECIV704", "professor": "Prof. Marcus Vinícius", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "7"},
    {"name": "Orçamento e Controle de Obras", "code": "ECIV705", "professor": "Profa. Pâmela", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "7"},
    {"name": "Superestruturas de Vias", "code": "ECIV801", "professor": "Prof. Fernando", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Sistema de Abastecimento de Água", "code": "ECIV802", "professor": "Profa. Tatiana", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Estrutura de Concreto Armado II", "code": "ECIV803", "professor": "Prof. Roldão", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Projeto de Fundações", "code": "ECIV804", "professor": "Prof. Bruno Carrilho", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Estágio Curricular Obrigatório", "code": "ECIV805", "professor": "Prof. Danilo / Enicléia", "schedule_day": "Segunda a Sexta", "schedule_time": "14:00-22:40", "period": "8"},
]

# Engenharia de Alimentos - Palmas
eng_alimentos_disciplines = [
    {"name": "Introdução a Microbiologia", "code": "SEAL005", "professor": "Profa. Solange", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "Ciências do Ambiente", "code": "SEAL003", "professor": "Profa. Valéria", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "Química Geral", "code": "SEAL004", "professor": "Prof. Donizete", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "Pré-Cálculo", "code": "SEAL001", "professor": "Profa. Laísa", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "Metodologia Científica e Tecnológica", "code": "SEAL002", "professor": "Prof. Guilherme", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "Formação e Atuação do Engenheiro de Alimentos", "code": "SEAL006", "professor": "Profa. Glêndara", "schedule_day": "Sábado", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "Algoritmo e Programação", "code": "SEAL009", "professor": "Prof. Daniel", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Cálculo I", "code": "SEAL008", "professor": "Prof. Paulo Alexandre", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Expressão Gráfica", "code": "SEAL011", "professor": "Profa. Maria Cristina", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Introdução a Prática Extensionista", "code": "SEAL012", "professor": "Profa. Márcia", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Química Orgânica", "code": "SEAL010", "professor": "Prof. Donizete", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Álgebra Linear e Geometria Analítica", "code": "SEAL007", "professor": "Prof. Paulo Alexandre", "schedule_day": "Sábado", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Estatística Experimental", "code": "SEAL018", "professor": "Prof. Joenes", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Física I", "code": "SEAL014", "professor": "Prof. Heverton", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Cálculo II", "code": "SEAL013", "professor": "Prof. Paulo Cleber", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Microbiologia de Alimentos", "code": "SEAL017", "professor": "Profa. Claúdia", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Bioquímica", "code": "SEAL016", "professor": "Profa. Solange", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Química Analítica", "code": "SEAL015", "professor": "Profa. Patrícia", "schedule_day": "Sábado", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Laboratório de Química Analítica", "code": "SEAL021", "professor": "Profa. Patrícia", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Práticas Extensionistas I", "code": "SEAL023", "professor": "Prof. Tarso", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Termodinâmica I", "code": "SEAL022", "professor": "Profa. Lina", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Cálculo III", "code": "SEAL019", "professor": "Prof. Paulo Cleber", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Física II", "code": "SEAL020", "professor": "Prof. Wanderley", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Física III", "code": "SEAL025", "professor": "Prof. Wanderley", "schedule_day": "Segunda-feira", "schedule_time": "08:00-09:40", "period": "5"},
    {"name": "Química de Alimentos", "code": "SEAL028", "professor": "Prof. Thiago", "schedule_day": "Terça-feira", "schedule_time": "08:00-09:40", "period": "5"},
    {"name": "Engenharia Bioquímica", "code": "SEAL029", "professor": "Prof. Thiago", "schedule_day": "Quarta-feira", "schedule_time": "08:00-09:40", "period": "5"},
    {"name": "Fundamentos da Engenharia de Alimentos", "code": "SEAL027", "professor": "Profa. Glêndara", "schedule_day": "Quinta-feira", "schedule_time": "08:00-09:40", "period": "5"},
    {"name": "Cálculo Numérico", "code": "SEAL024", "professor": "Prof. Paulo Alexandre", "schedule_day": "Sexta-feira", "schedule_time": "08:00-09:40", "period": "5"},
    {"name": "Fenômenos de Transporte I", "code": "SEAL026", "professor": "Prof. Itamar", "schedule_day": "Sábado", "schedule_time": "08:00-09:40", "period": "5"},
    {"name": "Fenômenos de Transportes II", "code": "SEAL032", "professor": "Prof. Itamar", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Análise de Alimentos", "code": "SEAL035", "professor": "Prof. Robert", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Matérias-Primas Alimentícias", "code": "SEAL034", "professor": "Profa. Zilda", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Termodinâmica II", "code": "SEAL033", "professor": "Profa. Lina", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Operações Unitárias I", "code": "SEAL030", "professor": "Profa. Laísa", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Laboratório de Física", "code": "SEAL031", "professor": "Prof. Wanderley", "schedule_day": "Sábado", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Operações Unitárias II", "code": "SEAL036", "professor": "Profa. Cilene", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "7"},
    {"name": "Mecânica e Ciência dos Materiais", "code": "SEAL037", "professor": "Prof. Sérgio", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "7"},
    {"name": "Empreendedorismo", "code": "SEAL038", "professor": "Prof. Guilherme", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "7"},
    {"name": "Práticas Extensionistas II", "code": "SEAL040", "professor": "Prof. Michelle / Pedro", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "7"},
    {"name": "Conservação de Alimentos", "code": "SEAL039", "professor": "Profa. Márcia", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "7"},
    {"name": "Tecnologia de Alimentos", "code": "SEAL042", "professor": "Prof. Aroldo", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "TCC 1", "code": "SEAL044", "professor": "Profa. Maria Cristina", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Análise Sensorial de Alimentos", "code": "SEAL043", "professor": "Prof. Robert", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Nutrição", "code": "SEAL045", "professor": "Prof. Thiago", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Operações Unitárias III", "code": "SEAL041", "professor": "Prof. Sérgio", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Embalagens de Alimentos", "code": "SEAL050", "professor": "Prof. Aroldo", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "9"},
    {"name": "Laboratório de Fenômenos de Transporte", "code": "SEAL047", "professor": "Profa. Cilene", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "9"},
    {"name": "Gerenciamento de Resíduos na Indústria de Alimentos", "code": "SEAL048", "professor": "Profa. Zilda", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "9"},
    {"name": "Projetos da Indústria de Alimentos I", "code": "SEAL049", "professor": "Prof. Abraham", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "9"},
    {"name": "Gestão da Qualidade na Indústria de Alimentos", "code": "SEAL052", "professor": "Profa. Michelle", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "10"},
    {"name": "Higiene e Legislação de Alimentos", "code": "SEAL053", "professor": "Profa. Claúdia", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "10"},
    {"name": "Desenvolvimento de Novos Produtos Alimentícios", "code": "SEAL054", "professor": "Prof. Laísa", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "10"},
    {"name": "Projetos da Indústria de Alimentos II", "code": "SEAL056", "professor": "Prof. Robert", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "10"},
    {"name": "TCC 2", "code": "SEAL055", "professor": "Profa. Maria Cristina", "schedule_day": "Sábado", "schedule_time": "08:00-11:40", "period": "10"},
]


async def seed_disciplines():
    client = AsyncIOMotorClient(mongo_url)
    db = client[db_name]
    
    # Course ID mappings
    course_map = {
        "arq-palmas": arquitetura_disciplines,
        "dir-arraias": direito_disciplines,
        "eng-amb-palmas": eng_ambiental_disciplines,
        "eng-civ-palmas": eng_civil_disciplines,
        "eng-ali-palmas": eng_alimentos_disciplines,
    }
    
    # Check if courses exist, add them if not
    course_details = {
        "arq-palmas": {"id": "arq-palmas", "name": "Arquitetura e Urbanismo", "campus": "Palmas"},
        "dir-arraias": {"id": "dir-arraias", "name": "Direito", "campus": "Arraias"},
        "eng-amb-palmas": {"id": "eng-amb-palmas", "name": "Engenharia Ambiental", "campus": "Palmas"},
        "eng-civ-palmas": {"id": "eng-civ-palmas", "name": "Engenharia Civil", "campus": "Palmas"},
        "eng-ali-palmas": {"id": "eng-ali-palmas", "name": "Engenharia de Alimentos", "campus": "Palmas"},
    }
    
    for course_id, details in course_details.items():
        existing = await db.courses.find_one({"id": course_id})
        if not existing:
            await db.courses.insert_one(details)
            print(f"Added course: {details['name']} - {details['campus']}")
    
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

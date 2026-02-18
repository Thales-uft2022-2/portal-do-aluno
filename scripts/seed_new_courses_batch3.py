#!/usr/bin/env python3
"""
Script to seed disciplines from 5 new PDF courses:
- Teatro - Palmas
- Pedagogia - Palmas
- Nutrição - Palmas
- Medicina - Palmas
- Jornalismo - Palmas
"""

import asyncio
import os
import uuid
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

load_dotenv('/app/backend/.env')

mongo_url = os.environ.get('MONGO_URL')
db_name = os.environ.get('DB_NAME')

# Teatro - Palmas
teatro_disciplines = [
    # 1º Período
    {"name": "Leitura e Produção de Textos", "code": "TEA101", "professor": "Profa. Karylleila", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "Sociedade, Cultura e Educação", "code": "TEA102", "professor": "Prof. Roberto Francisco", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "Recepção e Mediação Teatral", "code": "TEA103", "professor": "Profa. Thaíse Nardim", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "Montagem Cênica: Estudos Corporais", "code": "TEA104", "professor": "Profa. Liubliana", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "História da Arte", "code": "TEA105", "professor": "Profa. Noeci Messias", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "1"},
    # 2º Período
    {"name": "Estudos Culturais", "code": "TEA201", "professor": "Prof. Odi Alexander", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "2"},
    {"name": "Montagem Cênica: Práticas Vocais", "code": "TEA202", "professor": "Prof. Heitor Oliveira", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "2"},
    {"name": "Psicologia do Desenvolvimento e Aprendizagem", "code": "TEA203", "professor": "Profa. Raquel Castilho", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "2"},
    {"name": "Filosofia da Educação", "code": "TEA204", "professor": "Prof. José Soares", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "2"},
    {"name": "Jogos Teatrais", "code": "TEA205", "professor": "Profa. Daniela Rosante", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "2"},
    # 3º Período
    {"name": "Teatro Brasileiro", "code": "TEA301", "professor": "Profa. Roseli Bodnar", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "LIBRAS", "code": "TEA302", "professor": "Prof. Venícios", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "Arte Brasileira", "code": "TEA303", "professor": "Profa. Noeci Messias", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "Arte, Sociedade e Práticas Extensionistas", "code": "TEA304", "professor": "Prof. Odi Alexander", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "Montagem Cênica: Formas Animadas", "code": "TEA305", "professor": "Prof. Ricardo Malveira", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "3"},
    # 4º Período
    {"name": "Didática e Formação de Professores", "code": "TEA401", "professor": "Profa. Raquel Castilho", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "4"},
    {"name": "Dramaturgia e Crítica Teatral em Extensão", "code": "TEA402", "professor": "Profa. Roseli Bodnar", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "4"},
    {"name": "Política e Gestão da Educação Brasileira", "code": "TEA403", "professor": "Prof. Roberto Carvalho", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "4"},
    {"name": "Montagem Cênica: Relações Étnico-Raciais", "code": "TEA404", "professor": "Prof. Gustavo Henrique", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "4"},
    {"name": "Educação e Tecnologias Contemporâneas", "code": "TEA405", "professor": "Profa. Maria Ecilene", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "4"},
    # 5º Período
    {"name": "Estágio Supervisionado I - Observação", "code": "TEA501", "professor": "Profa. Dalila", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Pesquisa e Prática Pedagógica Teatral I", "code": "TEA502", "professor": "Profa. Renata Ferreira", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Teatro Mundial I", "code": "TEA503", "professor": "Profa. Bárbara", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Montagem Cênica: Encenação", "code": "TEA504", "professor": "Profa. Bárbara", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Dança, Criatividade e Corporeidade (Optativa)", "code": "TEA505", "professor": "Prof. Liubliana", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "5"},
    # 6º Período
    {"name": "Pesquisa e Prática Pedagógica Teatral II", "code": "TEA601", "professor": "Profa. Rosa Ana Gubert", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "6"},
    {"name": "Estágio Supervisionado II - Ensino Fundamental", "code": "TEA602", "professor": "Profa. Adriana Martins", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "6"},
    {"name": "Teatro(s) de Rua e Arte Pública", "code": "TEA603", "professor": "Profa. Daniela Rosante", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "6"},
    {"name": "Práticas Cênicas Extensionistas I", "code": "TEA604", "professor": "Profa. Márcia", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "6"},
    {"name": "Teatro Mundial II", "code": "TEA605", "professor": "Prof. Gustavo Henrique", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "6"},
    # 7º Período
    {"name": "Projeto de TCC", "code": "TEA701", "professor": "Profa. Maria Ecilene", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Pesquisa e Prática Pedagógica Teatral III", "code": "TEA702", "professor": "Profa. Dalila", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Práticas Cênicas Extensionistas II", "code": "TEA703", "professor": "Prof. Heitor", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Montagem Cênica: Solos", "code": "TEA704", "professor": "Prof. Juliano Casimiro", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Estágio Supervisionado III - Ensino Médio", "code": "TEA705", "professor": "Profa. Rosa Ana Gubert", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "7"},
    # 8º Período
    {"name": "Montagem Cênica: Processos Colaborativos", "code": "TEA801", "professor": "Profa. Thaíse Nardim", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "8"},
    {"name": "Práticas da Cena Optativa III", "code": "TEA802", "professor": "Profa. Márcia", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "8"},
    {"name": "Poéticas do Ator", "code": "TEA803", "professor": "Prof. Ricardo Malveira", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "8"},
    {"name": "Práticas Pedagógicas Teatrais em Extensão II", "code": "TEA804", "professor": "Profa. Renata Ferreira", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "8"},
    {"name": "Práticas Pedagógicas Teatrais em Extensão I", "code": "TEA805", "professor": "Profa. Dalila", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "8"},
    {"name": "Estágio Supervisionado IV - Educação Não-Formal", "code": "TEA806", "professor": "Prof. Juliano Casimiro", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "8"},
    {"name": "TCC", "code": "TEA807", "professor": "Prof. Juliano Casimiro", "schedule_day": "Sábado", "schedule_time": "08:00-11:40", "period": "8"},
]

# Pedagogia - Palmas
pedagogia_disciplines = [
    {"name": "Eixo Curricular I - Núcleo de Estudos Básicos", "code": "5PED2001", "professor": "Dr. Paulo Adler, Dra. Jocyléia Santana e outros", "schedule_day": "Segunda a sexta-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "Eixo Curricular II - Conhecimento Profissional", "code": "5PED2002", "professor": "Dra. Carmem Artioli, Dra. Denise Capuzzo e outros", "schedule_day": "Segunda a sexta-feira", "schedule_time": "19:00-22:40", "period": "2"},
    {"name": "Eixo Curricular III - Escola e Docência", "code": "5PED2003", "professor": "Dr. Luiz Mazzarolo, Dra. Amanda Leite e outros", "schedule_day": "Segunda a sexta-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "Eixo Curricular IV - Aprofundamento e Diversificação", "code": "5PED2004", "professor": "Dra. Denise Capuzzo, Dr. José Damião e outros", "schedule_day": "Segunda a sexta-feira", "schedule_time": "19:00-22:40", "period": "4"},
    {"name": "Estágio na Educação Infantil (Creche e Pré-Escola)", "code": "5PED2005", "professor": "Prof. Não Definido", "schedule_day": "Segunda a sexta-feira", "schedule_time": "19:00-22:40", "period": "4"},
    {"name": "Eixo Curricular V - Currículo, Gestão e Política", "code": "5PED2006", "professor": "Dr. José Damião, Dra. Amanda Leite e outros", "schedule_day": "Segunda a sexta-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Estágio dos Anos Iniciais do Ensino Fundamental", "code": "5PED2007", "professor": "Dr. José Carlos", "schedule_day": "Segunda a sexta-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Eixo Curricular VI - Engajamento Profissional", "code": "5PED2008", "professor": "Dra. Jocyléia Santana, Dra. Neila B. Osório e outros", "schedule_day": "Segunda a sexta-feira", "schedule_time": "19:00-22:40", "period": "6"},
    {"name": "Estágio na Educação de Jovens e Adultos", "code": "5PED2009", "professor": "Prof. Não Definido", "schedule_day": "Segunda a sexta-feira", "schedule_time": "19:00-22:40", "period": "6"},
    {"name": "Eixo Curricular VII - Estudos Integradores", "code": "5PED2010", "professor": "Dr. Venícios Cassiano, Dr. Francisco Gilson e outros", "schedule_day": "Segunda a sexta-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Estágio na Área de Serviços e Apoio Escolar", "code": "5PED2011", "professor": "Dr. Venícios Linden, Me. Nadia Flauzino", "schedule_day": "Segunda a sexta-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Língua Brasileira de Sinais", "code": "5PED2012", "professor": "Prof. Não Definido", "schedule_day": "Segunda a sexta-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Eixo Curricular VIII - Atividades Complementares", "code": "5PED2013", "professor": "Drª Juciley Evangelista, Me. Clebson Gomes", "schedule_day": "Segunda a sexta-feira", "schedule_time": "19:00-22:40", "period": "8"},
    {"name": "Estágio de Gestão e Coordenação Pedagógica", "code": "5PED2014", "professor": "Dr. Paulo Adler, Dra. Rosilene Lagares", "schedule_day": "Segunda a sexta-feira", "schedule_time": "19:00-22:40", "period": "8"},
    {"name": "Seminários de TCC", "code": "5PED2015", "professor": "Dra. Kátia Cristina", "schedule_day": "Segunda a sexta-feira", "schedule_time": "19:00-22:40", "period": "8"},
]

# Nutrição - Palmas
nutricao_disciplines = [
    # 1º Período
    {"name": "Bioquímica Básica", "code": "NUT101", "professor": "Prof. Não Definido", "schedule_day": "Segunda-feira", "schedule_time": "08:00-09:40", "period": "1"},
    {"name": "Ciências Sociais e Políticas de Saúde", "code": "NUT102", "professor": "Prof. Não Definido", "schedule_day": "Terça-feira", "schedule_time": "08:00-09:40", "period": "1"},
    {"name": "Biologia Celular, Tecidual e do Desenvolvimento", "code": "NUT103", "professor": "Prof. Fábio", "schedule_day": "Quarta-feira", "schedule_time": "10:00-11:40", "period": "1"},
    {"name": "Introdução às Ações Curriculares de Extensão", "code": "NUT104", "professor": "Profa. Eliane Marques", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "Anatomia Humana", "code": "NUT105", "professor": "Profa. Tainá de Abreu", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "A Construção do Pensamento das Profissões da Saúde", "code": "NUT106", "professor": "Prof. Iraildo Francisco Soares", "schedule_day": "Sexta-feira", "schedule_time": "10:00-11:40", "period": "1"},
    # 2º Período
    {"name": "Fisiologia", "code": "NUT201", "professor": "Profa. Daniele Seipel", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Imunologia", "code": "NUT202", "professor": "Profa. Aurea Welter", "schedule_day": "Quarta-feira", "schedule_time": "08:00-09:40", "period": "2"},
    {"name": "Psicologia e Saberes Coletivos", "code": "NUT203", "professor": "Profa. Marta Azevedo", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Educação Popular em Saúde", "code": "NUT204", "professor": "Profa. Reijane Pinheiro", "schedule_day": "Segunda-feira", "schedule_time": "10:00-11:40", "period": "2"},
    {"name": "Epidemiologia e Bioestatística Aplicada", "code": "NUT205", "professor": "Prof. José Gerley Díaz Castro", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "2"},
    {"name": "Alimentos, Nutrientes e Alimentação Loco-Regional", "code": "NUT206", "professor": "Profa. Luciana Carla Holzbach", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "period": "2"},
    {"name": "Genética e Biologia Molecular", "code": "NUT207", "professor": "Profa. Ana Kleiber Pessoa Borges", "schedule_day": "Quarta-feira", "schedule_time": "14:00-17:40", "period": "2"},
    {"name": "Saúde Comunitária e Integralidade da Assistência", "code": "NUT208", "professor": "Profa. Thayza Miranda Pereira", "schedule_day": "Quinta-feira", "schedule_time": "14:00-17:40", "period": "2"},
    # 3º Período
    {"name": "Farmacologia", "code": "NUT301", "professor": "Prof. Guilherme Nobre L. do Nascimento", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Parasitologia", "code": "NUT302", "professor": "Profa. Aurea Welter", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Patologia Geral", "code": "NUT303", "professor": "Profa. Ana Kleiber Pessoa Borges", "schedule_day": "Terça-feira", "schedule_time": "10:00-11:40", "period": "3"},
    {"name": "Gestão Ambiental em Saúde", "code": "NUT304", "professor": "Prof. José Gerley Díaz Castro", "schedule_day": "Quarta-feira", "schedule_time": "08:00-09:40", "period": "3"},
    {"name": "Metodologia Científica", "code": "NUT305", "professor": "Profa. Angela Lima Pereira", "schedule_day": "Quarta-feira", "schedule_time": "10:00-11:40", "period": "3"},
    {"name": "Componente Curricular de Extensão I", "code": "NUT306", "professor": "Prof. José Gerley Díaz Castro", "schedule_day": "Quinta-feira", "schedule_time": "08:00-17:40", "period": "3"},
    {"name": "Avaliação Nutricional", "code": "NUT307", "professor": "Profa. Kellen Cristine Silva", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "3"},
    {"name": "Microbiologia Geral", "code": "NUT308", "professor": "Profa. Claudia Jaqueline Fialho", "schedule_day": "Terça-feira", "schedule_time": "13:00-17:40", "period": "3"},
    # 4º Período
    {"name": "Planejamento Dietético", "code": "NUT401", "professor": "Profa. Renata Junqueira Pereira", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Análise, Composição e Tecnologia de Alimentos", "code": "NUT402", "professor": "Profa. Caroline Roberta Freitas Pires", "schedule_day": "Quarta-feira", "schedule_time": "08:00-17:40", "period": "4"},
    {"name": "Educação Alimentar e Nutricional", "code": "NUT403", "professor": "Profa. Renata Andrade de Medeiros Moreira", "schedule_day": "Segunda-feira", "schedule_time": "10:00-11:40", "period": "4"},
    {"name": "Bioquímica Aplicada à Nutrição", "code": "NUT404", "professor": "Prof. Guilherme Nobre L. do Nascimento", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "4"},
    {"name": "Técnica Dietética", "code": "NUT405", "professor": "Prof. Gleyson Moura dos Santos", "schedule_day": "Sexta-feira", "schedule_time": "08:00-16:40", "period": "4"},
    {"name": "Suporte Nutricional", "code": "NUT406", "professor": "Profa. Araída Dias Pereira", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "period": "4"},
    # 5º Período
    {"name": "Componente Curricular de Extensão II", "code": "NUT501", "professor": "Profa. Kenya Lima de Araújo", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "5"},
    {"name": "Nutrição nos Ciclos da Vida", "code": "NUT502", "professor": "Profa. Kellen Cristine Silva", "schedule_day": "Quarta-feira", "schedule_time": "14:00-17:40", "period": "5"},
    {"name": "Microbiologia, Higiene e Controle Sanitário de Alimentos", "code": "NUT503", "professor": "Profa. Claudia Jaqueline Fialho", "schedule_day": "Sexta-feira", "schedule_time": "14:00-17:40", "period": "5"},
    {"name": "Terapia Nutricional nos Processos Patológicos I", "code": "NUT504", "professor": "Profa. Araída Dias Pereira", "schedule_day": "Quinta-feira", "schedule_time": "14:00-17:40", "period": "5"},
    {"name": "Planejamento Físico-Funcional de UANs", "code": "NUT505", "professor": "Profa. Tatiana Evangelista", "schedule_day": "Terça-feira", "schedule_time": "08:00-09:40", "period": "5"},
    {"name": "Segurança Alimentar e Nutricional", "code": "NUT506", "professor": "Profa. Eloise Schott", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "5"},
    # 6º Período
    {"name": "Alimentação Escolar (Optativa)", "code": "NUT601", "professor": "Profa. Silvia Myrelly", "schedule_day": "Sexta-feira", "schedule_time": "14:00-15:40", "period": "6"},
    {"name": "Alimentos Funcionais (Optativa)", "code": "NUT602", "professor": "Prof. Iraildo Francisco Soares", "schedule_day": "Quinta-feira", "schedule_time": "14:00-15:40", "period": "6"},
    {"name": "Componente Curricular de Extensão III", "code": "NUT603", "professor": "Prof. Rodolfo Castilho Clemente", "schedule_day": "Quarta-feira", "schedule_time": "13:00-17:40", "period": "6"},
    {"name": "Componente Curricular de Extensão IV", "code": "NUT604", "professor": "Prof. Gleyson Moura dos Santos", "schedule_day": "Quinta-feira", "schedule_time": "10:00-15:40", "period": "6"},
    {"name": "Fisiologia do Exercício Aplicada à Nutrição (Optativa)", "code": "NUT605", "professor": "Profa. Erika da Silva Maciel", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Gestão de Carreira e Marketing em Nutrição", "code": "NUT606", "professor": "Profa. Tatiana Evangelista", "schedule_day": "Terça-feira", "schedule_time": "10:00-11:40", "period": "6"},
    {"name": "Gestão de Nutrição em Alimentação Coletiva", "code": "NUT607", "professor": "Profa. Tatiana Evangelista", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Nutrição em Esporte e Exercício Físico", "code": "NUT608", "professor": "Profa. Tatienne Neder", "schedule_day": "Quinta-feira", "schedule_time": "08:00-09:40", "period": "6"},
    {"name": "Relações Étnico-Raciais e Saúde", "code": "NUT609", "professor": "Profa. Reijane Pinheiro", "schedule_day": "Terça-feira", "schedule_time": "16:00-17:40", "period": "6"},
    {"name": "Terapia Nutricional nos Processos Patológicos II", "code": "NUT610", "professor": "Profa. Araída Dias Pereira", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "6"},
    # 7º Período
    {"name": "Estágio Supervisionado em Nutrição Clínica", "code": "NUT701", "professor": "Profa. Luciana Carla Holzbach", "schedule_day": "Segunda a sexta-feira", "schedule_time": "07:00-18:00", "period": "7"},
    {"name": "Estágio em Nutrição Social e Internato Rural", "code": "NUT702", "professor": "Prof. Rodolfo Castilho Clemente", "schedule_day": "Segunda a sexta-feira", "schedule_time": "07:00-14:00", "period": "7"},
    {"name": "Estágio em Nutrição em Saúde Coletiva", "code": "NUT703", "professor": "Profa. Sônia Lopes Pinto", "schedule_day": "Segunda a sexta-feira", "schedule_time": "07:00-14:00", "period": "7"},
    # 8º Período
    {"name": "Estágio em Serviços de Alimentação e Nutrição", "code": "NUT801", "professor": "Prof. Gleyson Moura dos Santos", "schedule_day": "Segunda a sexta-feira", "schedule_time": "07:00-14:00", "period": "8"},
    {"name": "Práticas em Ambulatório de Especialidades", "code": "NUT802", "professor": "Prof. Iraildo Francisco Soares", "schedule_day": "Quinta-feira", "schedule_time": "14:00-17:40", "period": "8"},
    {"name": "TCC II", "code": "NUT803", "professor": "Profa. Renata Ferreira Santana", "schedule_day": "Terça-feira", "schedule_time": "14:00-15:40", "period": "8"},
]

# Medicina - Palmas
medicina_disciplines = [
    # 1º Período
    {"name": "Prática de Saúde", "code": "MED101", "professor": "Prof. Rogério", "schedule_day": "Segunda-feira", "schedule_time": "07:30-10:00", "period": "1"},
    {"name": "Introdução à Antropologia", "code": "MED102", "professor": "Prof. Héber", "schedule_day": "Terça-feira", "schedule_time": "07:30-10:00", "period": "1"},
    {"name": "Ecologia Qualidade de Vida na Amazônia", "code": "MED103", "professor": "Prof. Renato", "schedule_day": "Quarta-feira", "schedule_time": "08:20-12:00", "period": "1"},
    {"name": "Fund. das Ciências Básicas da Saúde", "code": "MED104", "professor": "Profa. Jaqueline", "schedule_day": "Quinta-feira", "schedule_time": "08:20-17:40", "period": "1"},
    {"name": "Embriologia", "code": "MED105", "professor": "Profa. Ana", "schedule_day": "Sexta-feira", "schedule_time": "08:20-12:00", "period": "1"},
    {"name": "Psicologia Ciência da Vida", "code": "MED106", "professor": "Profa. Leila", "schedule_day": "Quarta-feira", "schedule_time": "14:00-16:30", "period": "1"},
    {"name": "Saúde Coletiva", "code": "MED107", "professor": "Profa. Kelly", "schedule_day": "Segunda-feira", "schedule_time": "14:50-18:30", "period": "1"},
    # 2º Período
    {"name": "Integradas Multidisciplinares I", "code": "MED201", "professor": "Profa. Gessi, Gabriela, Victor, Leandro", "schedule_day": "Segunda a sexta-feira", "schedule_time": "07:30-17:40", "period": "2"},
    {"name": "Genética", "code": "MED202", "professor": "Profa. Jaqueline", "schedule_day": "Terça-feira", "schedule_time": "07:30-11:10", "period": "2"},
    {"name": "Métodos Técnicas de Pesquisa", "code": "MED203", "professor": "Profa. Talita", "schedule_day": "Quarta-feira", "schedule_time": "07:30-12:00", "period": "2"},
    {"name": "Biofísica", "code": "MED204", "professor": "Profa. Núbia", "schedule_day": "Quinta-feira", "schedule_time": "19:00-21:30", "period": "2"},
    {"name": "Telessaúde (Optativa)", "code": "MED205", "professor": "Profa. Michelle", "schedule_day": "Sexta-feira", "schedule_time": "14:50-17:40", "period": "2"},
    # 3º Período
    {"name": "Integradas Multidisciplinares II", "code": "MED301", "professor": "Profa. Gabriela, Anderson, Erminiana, Leandro", "schedule_day": "Segunda a sexta-feira", "schedule_time": "07:30-17:40", "period": "3"},
    {"name": "Saúde da Família - Vivência em Atenção Básica I", "code": "MED302", "professor": "Profa. Maria", "schedule_day": "Quarta-feira", "schedule_time": "07:30-10:00", "period": "3"},
    {"name": "Bioética - Aspectos Éticos Legais", "code": "MED303", "professor": "Prof. Pedro", "schedule_day": "Quinta-feira", "schedule_time": "14:00-15:40", "period": "3"},
    {"name": "Epidemiologia", "code": "MED304", "professor": "Profa. Kelly", "schedule_day": "Sexta-feira", "schedule_time": "14:00-17:40", "period": "3"},
    {"name": "Bioinformática (Optativa)", "code": "MED305", "professor": "Prof. Horllys", "schedule_day": "Sexta-feira", "schedule_time": "15:40-18:30", "period": "3"},
    {"name": "Genética Variabilidade Humana (Optativa)", "code": "MED306", "professor": "Profa. Talita", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:20", "period": "3"},
    # 4º Período
    {"name": "Imunologia", "code": "MED401", "professor": "Prof. Jose", "schedule_day": "Terça-feira", "schedule_time": "07:30-15:40", "period": "4"},
    {"name": "Farmacologia Básica", "code": "MED402", "professor": "Profa. Poliana", "schedule_day": "Quarta-feira", "schedule_time": "07:30-12:00", "period": "4"},
    {"name": "Parasitologia Médica", "code": "MED403", "professor": "Profa. Sandra", "schedule_day": "Quinta-feira", "schedule_time": "07:30-12:00", "period": "4"},
    {"name": "Microbiologia Básica Médica", "code": "MED404", "professor": "Profa. Juliana", "schedule_day": "Segunda-feira", "schedule_time": "08:20-15:40", "period": "4"},
    {"name": "Anatomia Topográfica", "code": "MED405", "professor": "Profa. Gabriela, Victor", "schedule_day": "Quarta-feira", "schedule_time": "14:00-16:30", "period": "4"},
    {"name": "Patologia Geral", "code": "MED406", "professor": "Profa. Ana", "schedule_day": "Sexta-feira", "schedule_time": "14:00-19:20", "period": "4"},
    # 5º Período
    {"name": "Técnica Cirúrgica", "code": "MED501", "professor": "Prof. Itágores", "schedule_day": "Terça-feira", "schedule_time": "07:30-10:00", "period": "5"},
    {"name": "Anatomia Patológica I", "code": "MED502", "professor": "Prof. Virgilio, Arthur", "schedule_day": "Segunda-feira", "schedule_time": "08:20-12:00", "period": "5"},
    {"name": "Semiologia Médica I", "code": "MED503", "professor": "Prof. Carlos, Rebeca", "schedule_day": "Quarta-feira", "schedule_time": "08:20-15:40", "period": "5"},
    {"name": "Farmacologia Médica", "code": "MED504", "professor": "Profa. Sandra", "schedule_day": "Segunda-feira", "schedule_time": "10:20-18:30", "period": "5"},
    {"name": "Doenças Infecto-Parasitárias", "code": "MED505", "professor": "Prof. Olívia, Flávio", "schedule_day": "Terça-feira", "schedule_time": "10:20-17:40", "period": "5"},
    {"name": "Psicologia Médica", "code": "MED506", "professor": "Profa. Leila", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "5"},
    # 6º Período
    {"name": "Patologia Clínica", "code": "MED601", "professor": "Profa. Poliana", "schedule_day": "Terça a sexta-feira", "schedule_time": "07:30-12:00", "period": "6"},
    {"name": "Cirurgia Ambulatorial", "code": "MED602", "professor": "Prof. Harley, Paulo", "schedule_day": "Quarta-feira", "schedule_time": "08:20-17:40", "period": "6"},
    {"name": "Nutrologia", "code": "MED603", "professor": "Prof. Luiz", "schedule_day": "Quinta-feira", "schedule_time": "08:20-11:10", "period": "6"},
    {"name": "Semiologia Médica II", "code": "MED604", "professor": "Profa. Fernanda", "schedule_day": "Segunda-feira", "schedule_time": "14:00-18:30", "period": "6"},
    {"name": "Imaginologia I", "code": "MED605", "professor": "Prof. William", "schedule_day": "Sexta-feira", "schedule_time": "14:00-19:20", "period": "6"},
    {"name": "Anatomia Patológica II", "code": "MED606", "professor": "Prof. Arthur, Virgilio", "schedule_day": "Terça-feira", "schedule_time": "14:00-18:30", "period": "6"},
    {"name": "Gerenc. da Informação em Saúde", "code": "MED607", "professor": "Profa. Michelle", "schedule_day": "Quinta-feira", "schedule_time": "14:00-18:30", "period": "6"},
    # 7º Período
    {"name": "Saúde Mental", "code": "MED701", "professor": "Prof. Leonardo", "schedule_day": "Terça-feira", "schedule_time": "07:30-10:50", "period": "7"},
    {"name": "Saúde do Adulto I", "code": "MED702", "professor": "Prof. Pedro", "schedule_day": "Segunda e quinta-feira", "schedule_time": "07:30-17:40", "period": "7"},
    {"name": "Saúde da Mulher I", "code": "MED703", "professor": "Prof. Fábio", "schedule_day": "Sexta-feira", "schedule_time": "07:30-12:00", "period": "7"},
    {"name": "Saúde da Criança I", "code": "MED704", "professor": "Prof. Delcides", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "period": "7"},
    {"name": "Saúde Indígena", "code": "MED705", "professor": "Prof. Héber", "schedule_day": "Quarta-feira", "schedule_time": "14:00-17:40", "period": "7"},
    {"name": "Saúde do Idoso", "code": "MED706", "professor": "Prof. Luiz", "schedule_day": "Sexta-feira", "schedule_time": "14:00-16:30", "period": "7"},
    {"name": "Medicina Legal (Optativa)", "code": "MED707", "professor": "Prof. Paulo", "schedule_day": "Segunda-feira", "schedule_time": "19:00-21:30", "period": "7"},
    # 8º Período
    {"name": "Saúde da Criança II", "code": "MED801", "professor": "Prof. Fernando", "schedule_day": "Terça-feira", "schedule_time": "07:30-18:30", "period": "8"},
    {"name": "Saúde do Adulto II", "code": "MED802", "professor": "Prof. Adelmo", "schedule_day": "Quarta a quinta-feira", "schedule_time": "07:30-18:30", "period": "8"},
    {"name": "Saúde da Família - Vivência em Atenção Básica II", "code": "MED803", "professor": "Prof. Diego", "schedule_day": "Segunda-feira", "schedule_time": "07:30-15:40", "period": "8"},
    {"name": "Saúde da Mulher II", "code": "MED804", "professor": "Profa. Alessandra", "schedule_day": "Segunda e quinta-feira", "schedule_time": "09:10-18:30", "period": "8"},
    {"name": "Saúde do Trabalhador", "code": "MED805", "professor": "Prof. Frederico", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "period": "8"},
]

# Jornalismo - Palmas
jornalismo_disciplines = [
    # 1º Período
    {"name": "Filosofia e Jornalismo", "code": "JOR101", "professor": "Prof. José Lauro Martins", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "Redação Jornalística", "code": "JOR102", "professor": "Profa. Alice Agnes Spindola Mota", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "Produção de Textos I", "code": "JOR103", "professor": "Prof. Marco Túlio Pena Câmara", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "Sociologia e Jornalismo", "code": "JOR104", "professor": "Prof. Antônio José Pedroso Neto", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "História do Jornalismo", "code": "JOR105", "professor": "Prof. Fabio de Paula Assis Junior", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "Ações Curriculares de Extensão I", "code": "JOR106", "professor": "Prof. Eder Ahmad Charaf Eddine", "schedule_day": "Sábado", "schedule_time": "08:00-11:40", "period": "1"},
    # 2º Período
    {"name": "Técnicas de Reportagem e Entrevista", "code": "JOR201", "professor": "Profa. Maria de Fatima de Albuquerque", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Teorias da Comunicação", "code": "JOR202", "professor": "Prof. Sérgio Ricardo Soares Farias Silva", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Produção de Textos II", "code": "JOR203", "professor": "Prof. Marco Túlio Pena Camara", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Metodologia Científica", "code": "JOR204", "professor": "Profa. Maria José de Pinho", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Fundamentos da Fotografia", "code": "JOR205", "professor": "Profa. Cynthia Mara Miranda", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Ações Curriculares de Extensão II", "code": "JOR206", "professor": "Prof. Alan Kardec Martins Barbiero", "schedule_day": "Sábado", "schedule_time": "08:00-11:40", "period": "2"},
    # 3º Período
    {"name": "Antropologia e Jornalismo", "code": "JOR301", "professor": "Prof. Alan Kardec Martins Barbiero", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "Teorias do Jornalismo", "code": "JOR302", "professor": "Profa. Ingrid Pereira de Assis", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "Gêneros e Formatos Jornalísticos", "code": "JOR303", "professor": "Profa. Maria de Fatima de Albuquerque", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "Planejamento Visual e Editorial", "code": "JOR304", "professor": "Prof. Carlos Fernando Martins Franco", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "Fotojornalismo", "code": "JOR305", "professor": "Prof. Fábio D'Abadia de Sousa", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "Ações Curriculares de Extensão III", "code": "JOR306", "professor": "Prof. José Lauro Martins", "schedule_day": "Sábado", "schedule_time": "08:00-11:40", "period": "3"},
    # 4º Período
    {"name": "Ética no Jornalismo", "code": "JOR401", "professor": "Profa. Lucia Helena Mendes Pereira", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Radiojornalismo", "code": "JOR402", "professor": "Profa. Valquíria Guimarães da Silva", "schedule_day": "Terça e quarta-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Fundamentos e Linguagens do Audiovisual", "code": "JOR403", "professor": "Prof. Carlos Fernando Martins Franco", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Design em Interfaces Jornalísticas Digitais", "code": "JOR404", "professor": "Prof. Fabio de Paula Assis Junior", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Ações Curriculares de Extensão IV", "code": "JOR405", "professor": "Profa. Alice Agnes Spindola Mota", "schedule_day": "Sábado", "schedule_time": "08:00-11:40", "period": "4"},
    # 5º Período
    {"name": "Gestão e Assessoria de Comunicação", "code": "JOR501", "professor": "Profa. Celene Fidelis Frias Ferreira", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Ciberjornalismo", "code": "JOR502", "professor": "Profa. Liana Vidigal Rocha", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Jornalismo Local e Regional", "code": "JOR503", "professor": "Profa. Cynthia Mara Miranda", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Telejornalismo I", "code": "JOR504", "professor": "Prof. Tedson da Silva Souza", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Jornalismo, Política e Cidadania", "code": "JOR505", "professor": "Prof. Antonio José Pedroso Neto", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Ações Curriculares de Extensão V", "code": "JOR506", "professor": "Profa. Celene Fidelis Frias Ferreira", "schedule_day": "Sábado", "schedule_time": "08:00-11:40", "period": "5"},
    # 6º Período
    {"name": "Telejornalismo II", "code": "JOR601", "professor": "Prof. Tedson da Silva Souza", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Laboratório de Assessoria de Imprensa", "code": "JOR602", "professor": "Profa. Marluce Evangelista Carvalho Zacariotti", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Pesquisa em Jornalismo", "code": "JOR603", "professor": "Prof. Sérgio Ricardo Soares Farias Silva", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Crítica da Mídia", "code": "JOR604", "professor": "Prof. Miguel Angel Lomillos Garcia", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Produção em Jornalismo e Multimídia", "code": "JOR605", "professor": "Profa. Daniela Soares Pereira", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "6"},
    # 7º Período
    {"name": "Modelos de Gestão e Negócios em Jornalismo", "code": "JOR701", "professor": "Profa. Marluce Evangelista Carvalho Zacariotti", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Cultura e Meio Ambiente na Amazônia Legal", "code": "JOR702", "professor": "Profa. Lúcia Helena Mendes Pereira", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "TCC I", "code": "JOR703", "professor": "Profa. Ana Daisy Araújo Zagallo", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Jornalismo de Dados", "code": "JOR704", "professor": "Profa. Liana Vidigal Rocha", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Estágio Supervisionado", "code": "JOR705", "professor": "Profa. Adriana Tigre Lacerda Nilo", "schedule_day": "Sábado", "schedule_time": "08:00-11:40", "period": "7"},
    # 8º Período
    {"name": "Crítica da Mídia", "code": "JOR801", "professor": "Prof. Miguel Angel Lomillos Garcia", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "TCC II", "code": "JOR802", "professor": "Profa. Ana Daisy Araújo Zagallo", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Jornalismo Especializado II", "code": "JOR803", "professor": "Profa. Ingrid Pereira de Assis", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Representações Sociais e Mídia (Optativa)", "code": "JOR804", "professor": "Prof. Eder Ahmad Charaf Eddine", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Oficina de Roteiros Ficcionais (Optativa)", "code": "JOR805", "professor": "Prof. Carlos Fernando Martins Franco", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Gestão de Marca Pessoal na Carreira Jornalística (Optativa)", "code": "JOR806", "professor": "Profa. Celene Fidelis Frias Ferreira", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "OPT"},
]


async def seed_disciplines():
    client = AsyncIOMotorClient(mongo_url)
    db = client[db_name]
    
    # Course ID mappings
    course_map = {
        "tea-palmas": teatro_disciplines,
        "ped-palmas": pedagogia_disciplines,
        "nut-palmas": nutricao_disciplines,
        "med-palmas": medicina_disciplines,
        "jor-palmas": jornalismo_disciplines,
    }
    
    # Check if courses exist, add them if not
    course_details = {
        "tea-palmas": {"id": "tea-palmas", "name": "Teatro", "campus": "Palmas", "code": "TEA-P"},
        "ped-palmas": {"id": "ped-palmas", "name": "Pedagogia", "campus": "Palmas", "code": "PED-P"},
        "nut-palmas": {"id": "nut-palmas", "name": "Nutrição", "campus": "Palmas", "code": "NUT-P"},
        "med-palmas": {"id": "med-palmas", "name": "Medicina", "campus": "Palmas", "code": "MED-P"},
        "jor-palmas": {"id": "jor-palmas", "name": "Jornalismo", "campus": "Palmas", "code": "JOR-P"},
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

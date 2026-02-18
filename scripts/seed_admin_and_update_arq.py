#!/usr/bin/env python3
"""
Script to:
1. Add Administração - Palmas disciplines
2. Update Arquitetura - Palmas disciplines (remove old and add new)
"""

import asyncio
import os
import uuid
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

load_dotenv('/app/backend/.env')

mongo_url = os.environ.get('MONGO_URL')
db_name = os.environ.get('DB_NAME')

# Administração - Palmas (PPC Novo)
administracao_disciplines = [
    # 1º Período - Noturno
    {"name": "Ciências Humanas e Sociais Aplicadas", "code": "ADM101", "professor": "Prof. Alex Pizzio", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "Introdução à Gestão", "code": "ADM102", "professor": "Prof. André Pugliese", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "Componente Curricular de Extensão (CCEX)", "code": "ADM103", "professor": "Prof. Cleiton Milagres", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "Introdução à Economia", "code": "ADM104", "professor": "Profa. Gabriela", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "Matemática Aplicada à Administração", "code": "ADM105", "professor": "Prof. Daniel", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "1"},
    # 2º Período - Matutino
    {"name": "Estatística Aplicada à Administração", "code": "ADM201", "professor": "Profa. Helga", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Economia Aplicada à Administração", "code": "ADM202", "professor": "Profa. Gabriela", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Comportamento Organizacional", "code": "ADM203", "professor": "Profa. Sandra", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Teoria das Organizações", "code": "ADM204", "professor": "Prof. João Will", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Contabilidade", "code": "ADM205", "professor": "Prof. Doriane Bilac", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "2"},
    # 3º Período - Noturno
    {"name": "Ação Curricular de Extensão (ACE I)", "code": "ADM301", "professor": "Prof. Edi Benini", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "Gestão de Processos", "code": "ADM302", "professor": "Profa. Suzana Gilioli", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "Direito Aplicado I", "code": "ADM303", "professor": "Prof. Alessandro Canedo", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "Estratégia Organizacional", "code": "ADM304", "professor": "Prof. Flávio Pacheco", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "3"},
    {"name": "Gestão de Custos e Tributos", "code": "ADM305", "professor": "Prof. Doriane Bilac", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "3"},
    # 4º Período - Matutino
    {"name": "Matemática Financeira", "code": "ADM401", "professor": "Prof. Delson", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Gestão Estratégica de Pessoas", "code": "ADM402", "professor": "Profa. Sandra Alberta", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Direito Aplicado II", "code": "ADM403", "professor": "Prof. Alessandro Canedo", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Economia Brasileira e Tocantinense", "code": "ADM404", "professor": "Prof. Edi Benini", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Gestão da Informação e do Conhecimento", "code": "ADM405", "professor": "Prof. André Pugliese", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "4"},
    # 5º Período - Noturno
    {"name": "Administração de Marketing", "code": "ADM501", "professor": "Prof. Delson", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Logística e Cadeia de Suprimentos", "code": "ADM502", "professor": "Prof. Romário", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Administração da Produção e Operações", "code": "ADM503", "professor": "Prof. Milton J Monteiro", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Finanças Empresariais", "code": "ADM504", "professor": "Prof. José Olortegui", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "5"},
    {"name": "Ação Curricular de Extensão (ACE II)", "code": "ADM505", "professor": "Profa. Mariana", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "5"},
    # 6º Período - Matutino
    {"name": "Análise de Investimentos Empresariais", "code": "ADM601", "professor": "Prof. José Olortegui", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Metodologia da Pesquisa", "code": "ADM602", "professor": "Profa. Lia Almeida", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Empreendedorismo, Startups e Inovação", "code": "ADM603", "professor": "Prof. Kleber", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Pesquisa de Mercado e Comportamento do Consumidor", "code": "ADM604", "professor": "Prof. Flávio Pacheco", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Modelos de Tomada de Decisão", "code": "ADM605", "professor": "Prof. Daniel Martins", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "6"},
    # 7º Período - Noturno
    {"name": "Tópicos Especiais em Administração", "code": "ADM701", "professor": "Prof. Will", "schedule_day": "Segunda-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Optativa - Gestão Pública", "code": "ADM702", "professor": "Profa. Lia Almeida", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Gestão de Serviços e Varejo", "code": "ADM703", "professor": "Prof. Romário", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Comunicação e Negociação", "code": "ADM704", "professor": "Prof. Kleber", "schedule_day": "Quinta-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "Ação Curricular de Extensão (ACE III)", "code": "ADM705", "professor": "Profa. Helga", "schedule_day": "Sexta-feira", "schedule_time": "19:00-22:40", "period": "7"},
    {"name": "TCC I", "code": "ADM706", "professor": "Profa. Suzana", "schedule_day": "Sábado", "schedule_time": "08:00-11:40", "period": "7"},
    # 8º Período - Matutino
    {"name": "Optativa - Gestão de Cooperativas", "code": "ADM801", "professor": "Prof. Romário", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Optativa - Gestão de Empreendimentos Rurais", "code": "ADM802", "professor": "Prof. Cleiton", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Optativa - Mercado Financeiro e de Capitais", "code": "ADM803", "professor": "Prof. Romário", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Optativa - Gestão Inclusiva e da Diversidade", "code": "ADM804", "professor": "Profa. Sandra", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Optativa - Gestão da Qualidade", "code": "ADM805", "professor": "Profa. Mariana", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "TCC II", "code": "ADM806", "professor": "Prof. Milton J Monteiro", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Práticas Supervisionadas Obrigatórias", "code": "ADM807", "professor": "Profa. Doriane", "schedule_day": "Sábado", "schedule_time": "08:00-11:40", "period": "8"},
]

# Arquitetura e Urbanismo - Palmas (Atualizado)
arquitetura_disciplines = [
    # 1º Período
    {"name": "Sistemas Estruturais", "code": "ARQ101", "professor": "Prof. Thiago", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "Desenho de Arquitetura", "code": "ARQ102", "professor": "Profa. Fernanda / Profa. Marcieli", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "1"},
    {"name": "Estudos Elementares em Arquitetura", "code": "ARQ103", "professor": "Prof. Antônio", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "Materiais de Construção", "code": "ARQ104", "professor": "Prof. Dênis", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "period": "1"},
    {"name": "Conforto Ambiental 1", "code": "ARQ105", "professor": "Profa. Marcieli", "schedule_day": "Terça-feira", "schedule_time": "19:00-22:40", "period": "1"},
    {"name": "Concepção e Modelagem", "code": "ARQ106", "professor": "Prof. Eber", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "Projeto de Arquitetura 1 - Turma B", "code": "ARQ107", "professor": "Prof. Antônio", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "História e Crítica da Arq. e Cidade na Antiguidade Clássica", "code": "ARQ108", "professor": "Prof. Luiz Otávio", "schedule_day": "Quarta-feira", "schedule_time": "14:00-17:40", "period": "1"},
    {"name": "Projeto de Arquitetura 1 - Turma A", "code": "ARQ109", "professor": "Profa. Sarah", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "Desenho Técnico Assistido por Computador 1", "code": "ARQ110", "professor": "Profa. Heliara", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "1"},
    {"name": "Sistemas Construtivos", "code": "ARQ111", "professor": "Profa. Cláudia", "schedule_day": "Sexta-feira", "schedule_time": "14:00-17:40", "period": "1"},
    # 2º Período
    {"name": "Desenho e Plástica", "code": "ARQ201", "professor": "Prof. Tom Reis / Profa. Marcieli", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "História e Crítica da Arq. e Cidade no Brasil Colônia", "code": "ARQ202", "professor": "Prof. Luiz Otávio", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Conforto Ambiental 2", "code": "ARQ203", "professor": "Profa. Mariela", "schedule_day": "Terça-feira", "schedule_time": "14:00-17:40", "period": "2"},
    {"name": "Projeto de Arquitetura 2 - Turma A", "code": "ARQ204", "professor": "Prof. Pedro", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Projeto de Arquitetura 2 - Turma B", "code": "ARQ205", "professor": "Profa. Luiza", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "2"},
    {"name": "Desenho Técnico Assistido por Computador 2", "code": "ARQ206", "professor": "Profa. Heliara", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "2"},
    # 3º Período
    {"name": "História e Crítica da Arq. e Cidade no Brasil Moderno e Contemp.", "code": "ARQ301", "professor": "Profa. Patrícia LAHAC", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Fundamentos de Análise Estrutural", "code": "ARQ302", "professor": "Prof. Dênis", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Paisagismo", "code": "ARQ303", "professor": "Prof. José Marcelo", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "Sociologia Urbana", "code": "ARQ304", "professor": "Prof. Vandillo", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "3"},
    {"name": "História e Crítica da Arq. Medieval, Renascentista e Barroca", "code": "ARQ305", "professor": "Prof. Beto", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "3"},
    # 4º Período
    {"name": "Estudos Elementares em Urbanismo", "code": "ARQ401", "professor": "Profa. Olivia", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "História da Arte (Optativa)", "code": "ARQ402", "professor": "Profa. Marina", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "4"},
    {"name": "História da Arq. e Cidade, da Modernidade à Eclosão do Mov. Mod.", "code": "ARQ403", "professor": "Profa. Fernanda", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Instalações Prediais Hidrossanitárias", "code": "ARQ404", "professor": "Prof. Rodrigo", "schedule_day": "Quarta-feira", "schedule_time": "19:00-22:40", "period": "4"},
    {"name": "Projeto de Arquitetura 4 - Turma B", "code": "ARQ405", "professor": "Profa. Luiza", "schedule_day": "Quarta-feira", "schedule_time": "14:00-17:40", "period": "4"},
    {"name": "Estética, Arquitetura, Arte e Política", "code": "ARQ406", "professor": "Profa. Fernanda", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "4"},
    {"name": "Ação Curricular de Extensão 1", "code": "ARQ407", "professor": "Prof. Edis", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "4"},
    # 5º Período
    {"name": "Infraestrutura Urbana", "code": "ARQ501", "professor": "Profa. Germana", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "5"},
    {"name": "Projeto de Concreto Armado", "code": "ARQ502", "professor": "Prof. Thiago", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "5"},
    {"name": "Instalações Prediais Elétricas", "code": "ARQ503", "professor": "Prof. Rodrigo", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "5"},
    {"name": "Projeto de Arquitetura 3", "code": "ARQ504", "professor": "Profa. Mariela / Prof. Pedro", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "5"},
    {"name": "Projeto de Arquitetura 4 - Turma A", "code": "ARQ505", "professor": "Profa. Regina", "schedule_day": "Quarta-feira", "schedule_time": "14:00-17:40", "period": "5"},
    {"name": "História e Crítica da Arq. e Cidade Moderna e Contemporânea", "code": "ARQ506", "professor": "Profa. Patrícia", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "5"},
    {"name": "Arquitetura da Paisagem", "code": "ARQ507", "professor": "Prof. José Marcelo", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "5"},
    # 6º Período
    {"name": "Transporte Urbano e Regional", "code": "ARQ601", "professor": "Profa. Betty", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Projeto Urbano 1", "code": "ARQ602", "professor": "Profa. Germana / Profa. Lucimara", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "6"},
    {"name": "Orçamento e Planejamento", "code": "ARQ603", "professor": "Profa. Cláudia", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "6"},
    # 7º Período
    {"name": "Introdução ao Projeto Urbano - Turmas A e B", "code": "ARQ701", "professor": "Profa. Lucimara / Profa. Giuliana", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "7"},
    {"name": "Planejamento Urbano e Regional", "code": "ARQ702", "professor": "Profa. Bia", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "7"},
    {"name": "Ação Curricular de Extensão 3", "code": "ARQ703", "professor": "Profa. Giuliana", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "7"},
    {"name": "Projeto de Arquitetura 4 - Turma A", "code": "ARQ704", "professor": "Profa. Regina", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "7"},
    {"name": "Teoria e Prática da Preservação Urbana e Arquitetônica", "code": "ARQ705", "professor": "Prof. Edis", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "7"},
    {"name": "D.T.A.C. 3 (Optativa)", "code": "ARQ706", "professor": "Profa. Regina", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "7"},
    {"name": "Projeto de Arquitetura 5 - Turma A", "code": "ARQ707", "professor": "Profa. Sarah", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "7"},
    # 8º Período
    {"name": "Projeto de Arquitetura 5 - Turma B", "code": "ARQ801", "professor": "Prof. Beto", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Ação Curricular de Extensão 2", "code": "ARQ802", "professor": "Prof. Eber", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Projeto Urbano 2", "code": "ARQ803", "professor": "Profa. Olivia / Profa. Giuliana", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Teoria e História da Preservação Urbana e Arquitetônica", "code": "ARQ804", "professor": "Prof. Edis", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "8"},
    {"name": "Metodologia Científica (Optativa)", "code": "ARQ805", "professor": "Profa. Betty", "schedule_day": "Quarta-feira", "schedule_time": "08:00-11:40", "period": "8"},
    # 9º Período
    {"name": "Projeto de Arquitetura 6 - Turma A", "code": "ARQ901", "professor": "Prof. Eber", "schedule_day": "Segunda-feira", "schedule_time": "08:00-11:40", "period": "9"},
    {"name": "F.M.E.R.M (Optativa)", "code": "ARQ902", "professor": "Profa. Betty", "schedule_day": "Segunda-feira", "schedule_time": "14:00-17:40", "period": "9"},
    {"name": "Projeto de Arquitetura 4 - Turma B", "code": "ARQ903", "professor": "Profa. Regina", "schedule_day": "Terça-feira", "schedule_time": "08:00-11:40", "period": "9"},
    {"name": "Estruturas de Prevenção e Combate a Incêndios (Optativa)", "code": "ARQ904", "professor": "Prof. Rodrigo", "schedule_day": "Quinta-feira", "schedule_time": "08:00-11:40", "period": "9"},
    {"name": "Projeto Urbano 3", "code": "ARQ905", "professor": "Profa. Bia", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "9"},
    {"name": "Estágio Supervisionado", "code": "ARQ906", "professor": "Prof. Antônio", "schedule_day": "Sexta-feira", "schedule_time": "08:00-11:40", "period": "9"},
]


async def seed_disciplines():
    client = AsyncIOMotorClient(mongo_url)
    db = client[db_name]
    
    # Add/update Administração - Palmas
    admin_course = {
        "id": "adm-palmas",
        "name": "Administração",
        "campus": "Palmas",
        "code": "ADM-P"
    }
    
    existing_admin = await db.courses.find_one({"id": "adm-palmas"})
    if not existing_admin:
        await db.courses.insert_one(admin_course)
        print(f"Added course: Administração - Palmas")
    
    # Check if adm-palmas already has disciplines
    existing_adm = await db.disciplines.count_documents({"course_id": "adm-palmas"})
    if existing_adm > 0:
        print(f"Course adm-palmas already has {existing_adm} disciplines. Skipping...")
    else:
        # Add administração disciplines
        disciplines_to_add = []
        for i, d in enumerate(administracao_disciplines):
            disciplines_to_add.append({
                "id": str(uuid.uuid4()),
                "code": d.get("code", f"ADM{i+100}"),
                "name": d["name"],
                "course_id": "adm-palmas",
                "credits": 4,
                "workload": 60,
                "professor": d["professor"],
                "schedule_day": d["schedule_day"],
                "schedule_time": d["schedule_time"],
                "room": f"Bloco J Sala {i % 6 + 101}",
                "turma": f"T. {d.get('period', '1')}",
                "spots": 40,
                "enrolled": 25 + (i % 15)
            })
        
        await db.disciplines.insert_many(disciplines_to_add)
        print(f"Added {len(disciplines_to_add)} disciplines for adm-palmas")
    
    # Update Arquitetura - Palmas
    # First, delete old disciplines for arq-palmas
    deleted = await db.disciplines.delete_many({"course_id": "arq-palmas"})
    print(f"Deleted {deleted.deleted_count} old disciplines from arq-palmas")
    
    # Add new arquitetura disciplines
    disciplines_to_add = []
    for i, d in enumerate(arquitetura_disciplines):
        disciplines_to_add.append({
            "id": str(uuid.uuid4()),
            "code": d.get("code", f"ARQ{i+100}"),
            "name": d["name"],
            "course_id": "arq-palmas",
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
    
    await db.disciplines.insert_many(disciplines_to_add)
    print(f"Added {len(disciplines_to_add)} disciplines for arq-palmas (updated)")
    
    client.close()


if __name__ == "__main__":
    asyncio.run(seed_disciplines())

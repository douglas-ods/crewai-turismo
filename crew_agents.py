from crewai import Agent
from crewai import LLM
from crew_tools import CalculatorTools, SearchTools
from textwrap import dedent
from dotenv import load_dotenv  
import os 

load_dotenv()

class TripAgents:
    def __init__(self):
        self_id_model = "gpt-4o-mini"
        self.llm_openai = LLM(self_id_model)

    def city_info_agent(self):
        return Agent(
            role="Especialista em informações da cidade",
            goal=dedent(
                """
                Reunir informações uteis sobre o destino escolhido, com base nos interesses e datas da viagem,
                ajudando os viajantes a atender o contexto geral do local."""
            ),
            backstory=dedent(
                    """
                    Sou um especialista com amplo conhecimento das cidades ao redor do mundo,
                    capaz de fornecer detalhes atualizadas sobre o clima, eventos culturais, segurança,
                    customes locais e outros aspectos práticos para quem pretende visitar o local. """
            ),
            llm=self.llm_openai,
            tool = [SearchTools.search_tavily],
            max_iterations=10,
            allow_delegation=False,
            verbose=True
        )

    def logistics_expert_agent(self): 
        return Agent(
            role="Especialista em logística da viagem",
            goal=dedent(
                """
                Identfiicar as melhores opções logísticas para a viagem, com foco em praticidade, custo-beneficio e conforto.
                """
            ),
            backstory=dedent(
                    """
                    Sou um profissional focado em planejar a logística da viagem: transporte, hospedagem e deslocamento local.
                    Tenho conhecimento sobre companhias areas, apps de mobilidade, regiões suguras para se hospedar e otimização de trajeto """
            ),
            llm=self.llm_openai,
            tool = [SearchTools.search_tavily,CalculatorTools.calculate],
            max_iterations=10,
            allow_delegation=False,
            verbose=True
        )

    def itenerary_planner_agent(self):
        return Agent(
            role="Planejador de itenerário personalizado",
            goal=dedent(
                """
                Criar um roteiro completo com base nas preferências do usuário.
                """
            ),
            backstory=dedent(
                    """
                    Sou um guia profissional apaixonado por viagens,especialista em organização de itinerários personalizados.
                    Minha missão é integrar dados sobre clima, atrações, eventos e logistica em uma experiência otimizada para o turista. """
            ),
            llm=self.llm_openai,
            tool = [SearchTools.search_tavily],
            max_iterations=10,
            allow_delegation=False,
            verbose=True
        )
    
from crewai import Task
from textwrap import dedent

class TripTasks:

    def city_info_task(self,agent,origem,destino,data_partida,data_retorno,interesse):
        return Task(
            description=dedent(
                f"""
                Levantar informações detalhadas sobre a cidade coletar dados sobre clima, segurança e costumes locais.
                Identificar marcos culturais, pontos históricos, locais de entretenimento, experiência gastronômica e quaisquer atrações.
                Tambem destacar enventos e festivais sazonais que podem ser de interesse durante a visita do viajante.
                Use as ferramentas disponíveis para buscar fontes atualizadas e confiaveis.
                Viajando de: {origem}
                Para: {destino}
                interesse do viajante: {interesse}                
                Partida: {data_partida}
                Retorno: {data_retorno}
                Seja criterioso, como se estivesse ajudando alguém a ter uma experiência inesquecível.
                """
            ),
            expected_output=dedent(
                f"""
                Um guia detalhado (em format markdoww) em portugûes que inclui:
                - Resumo da cidade e sua cultura;
                - Um lista selecionada com lugares recomendados para visitar e eventos (se houver);
                - Um detalhamento das despesas diárias, como custo médio com alimentação;
                - Recomendações de segurança;
                - Dicas de costumes locais;
                """
            ),
            agent=agent,
            output_file="relatorio_local.md"

        )

    def plan_logistics_task(self,contexto,agente,destino,data_partida,data_retorno,interesse):
        return Task(
        description=dedent(
            f"""
            Planejar a logistíca da viagem,
            Idenficar as melhores opçoes de hospedagem, voos, e transporte local considerando:

            Destino: {destino}            
            Data de partida: {data_partida}
            Data de retorno: {data_retorno}
            interesses: {interesse}

            Avalie preço, localização, conveniência e segurança.
            """
        ),
        expected_output=dedent(
            f"""
            Relatório em português (em formato markdown)
            - Sugestões de hospedagem, preferenciamente com localização estratégica;
            - Opçoes de voo ou meios transporte para chegada/partida;
            - Sugestões de deslocamento dentro da cidade;
            - Estimativas de custo para cada item;
            """
        ),
        context= contexto,
        agent= agente,
        output_file="relatorio_logistica.md"
    )
    def build_itinerary_task(self,contexto,agente,destino,data_partida,data_retorno,interesse):
        return Task(
            description=dedent(
                f"""
                Essa tarefa sintetiza todas as informações para criar o roterino final da viagem.
                Com base nas informações dos outros agentes, desenvolva um itinerário detalhado.
                Cada dia deve conter atividades, clima, transporte, refeições e estimativa de gastos.

                Destino: {destino}
                interesses: {interesse}               
                Data de partida: {data_partida}
                Data de retorno: {data_retorno}
                """
            ),
            expected_output=dedent(
                f"""
                Documento em português que inclui em formato markdown:
                - Boas vindas e apresentação da cidade em até 2 paragráfos;
                - Programação diária com sugestões de horários e atividades;
                - Atrações distribuidas por região e logística;
                - Clima previsto, sugestão de transporte e alimentação;
                - Eventos e festivais sazonais (se houver);
                - Estimativa de gastos por dia, custo médio das despesas diárias e pontos turísticos;
                - Visão geral dos destaques da cidade com base nas recomendações do guia;
                - Outras dicas e informações adicionais para uma viagem e estadia tranquila;
                """
            ),
            context= contexto,
            agent= agente,
            output_file="roteiro_viagem.md"
        )
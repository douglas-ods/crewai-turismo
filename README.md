# Planejamento de Viagens com CrewAI

## Problema de negócio

Agências que trabalham com roteiros personalizados gastam muito tempo entendendo o perfil de cada cliente, pesquisando atrações, organizando a ordem dos passeios, avaliando logística e consolidando tudo em um material final útil para o viajante. Esse processo é demorado, pouco escalável e exige esforço operacional elevado, a ponto de demandar reforço de equipe apenas para atender o volume e a complexidade dos pedidos. 

# Solução 

O projeto implementa um guia virtual de viagens baseado em múltiplos agentes com CrewAI, capaz de receber informações do usuário por uma interface Streamlit e gerar automaticamente relatórios em Markdown e PDF com roteiros personalizados. O sistema integra múltiplas fontes de dados (busca na web, cálculos) e coordena agentes especializados para entregar um resultado de alta qualidade em tempo real, reduzindo o tempo gasto por cliente de 2-3 horas para apenas alguns segundos.
A arquitetura divide responsabilidades entre agentes especialistas para aumentar foco, qualidade e facilidade de manutenção, refletindo uma abordagem mais próxima de equipes reais de planejamento e mais valorizada em projetos aplicados de IA. 

# Destaques do projeto:

- Problema real de negócio: automatização da criação de roteiros personalizados para uma agência de viagens.
- Arquitetura multiagente: separação entre pesquisa local, logística e montagem do itinerário.
- Aplicação ponta a ponta: entrada via interface, orquestração de agentes, geração de arquivos e exportação em PDF.
- Estrutura extensível: o estudo de caso prevê adição de novos agentes e novas funções no fluxo.
- Uso prático de IA: foco em automação aplicada, recomendação contextual e entrega utilizável por cliente final.

# Arquitetura 

- O sistema é organizado em três camadas principais:

1) Interface: formulário em Streamlit para coleta de origem, destino, datas e preferências do viajante.
2) Orquestração: uma crew sequencial do CrewAI coordena agentes e tarefas especializadas.
3) Entrega: os relatórios são gerados em Markdown e convertidos para PDF para facilitar o uso operacional. 
 

# Agentes

-Agente:city_info_agent
-Papel: Especialista em informações da cidade
-Responsabilidade principal: Pesquisa clima, cultura, segurança, atrações, costumes e eventos do destino 
​
-Agente:logistics_expert_agent
-Papel: Especialista em logística da viagem
-Responsabilidade principal: Sugere hospedagem, transporte, deslocamento local e estimativas de custo 
​
-Agente:itenerary_planner_agent
-Papel: Planejador de itinerário personalizado
-Responsabilidade principal: Consolida os dados anteriores em um roteiro final estruturado 

# Tarefas

-Tarefa: city_info_task
-Saída gerada: relatorio_local.md	
-Objetivo: Produzir um guia da cidade com contexto cultural, atrações, custos, segurança e costumes

​
-Tarefa: plan_logistics_task
-Saída gerada: relatorio_logistica.md
-Objetivo: Planejar hospedagem, chegada, saída, mobilidade urbana e custos 
​
-Tarefa: build_itinerary_task
-Saída gerada: roteiro_viagem.md
-Objetivo: Criar o itinerário final diário com atividades, clima, transporte, alimentação e gastos

# Stack utilizada

- Python para implementação principal 
- CrewAI para orquestração dos agentes e tarefas 
- Streamlit para interface do usuário
- markdown2 para conversão de Markdown em HTML
- xhtml2pdf para exportação dos relatórios em PDF
- dotenv para carregamento de variáveis de ambiente 
- Ferramentas de busca e cálculo integradas aos agentes para apoiar recomendações

# Como executar

1. Clonar o repositório e acessar a pasta do projeto:
git clone <url-do-repositorio>
cd <nome-do-repositorio>

2. Criar e ativar ambiente virtual
python -m venv .venv
source .venv/bin/activate

No Windows:
.venv\Scripts\activate

3. Instalar dependências
pip install -r requirements.txt

Caso ainda não exista um requirements.txt, as dependências visíveis no código incluem crewai, streamlit, python-dotenv, markdown2, xhtml2pdf e weasyprint

4. Configurar variáveis de ambiente
Crie um arquivo .env com as credenciais necessárias para o modelo e para as ferramentas de busca utilizadas pelos agentes, já que o projeto carrega variáveis via load_dotenv() e usa ferramentas externas de busca

Exemplo:
OPENAI_API_KEY=sua_chave
TAVILY_API_KEY=sua_chave

5. Executar a aplicação
streamlit run main.py

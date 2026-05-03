from crewai import Crew, Process 
from crew_agents import TripAgents
from crew_tasks import TripTasks
import os 
import streamlit as st
from crew_utils import capture_output
import shutil
from xhtml2pdf import pisa
import markdown2
import os
import sys
if sys.platform == "win32":
    os.environ["WEASYPRINT_DLL_DIRECTORIES"] = r"C:\msys64\mingw64\bin"
from weasyprint import HTML


output_dir = os.path.join(os.getcwd(), "viagem")
os.makedirs(output_dir, exist_ok=True)

files = {
"roteiro_viagem.md":"relatorio_viagem.pdf",
"relatorio_local.md":"relatorio_local.pdf",
"relatorio_logistica.md":"relatorio_logistica.pdf"
}

# Configurações do streamlit 
st.set_page_config(page_title="Planejamento de Viagens", page_icon="🌍", layout="wide")
st.title("Planejamento de Viagens")

class TripCrew:
    def __init__(self,origem,destino,data_partida,data_retorno,interesse):
        self.origem = origem
        self.destino = destino                        
        self.data_partida = data_partida
        self.data_retorno = data_retorno
        self.interesse = interesse
    def run(self):
        agentes = TripAgents()
        print(agentes.llm_openai)
        tarefas = TripTasks()

        city_info_agent = agentes.city_info_agent()
        plan_logistics_agent = agentes.logistics_expert_agent()
        build_itinerary_agent = agentes.itenerary_planner_agent()

        city_info_task = tarefas.city_info_task(city_info_agent,self.origem,self.destino,self.data_partida,self,self.interesse)
        plan_logistics_task = tarefas.plan_logistics_task([city_info_task],plan_logistics_agent,self.destino,self.data_partida,self.data_retorno,self.interesse)
        build_itinerary_task = tarefas.build_itinerary_task([city_info_task,plan_logistics_task],build_itinerary_agent,self.destino,self.data_partida,self.data_retorno,self.interesse)
      
        crew = Crew(
            agents=[city_info_agent,plan_logistics_agent,build_itinerary_agent],
            tasks=[city_info_task,plan_logistics_task,build_itinerary_task],
            process= Process.sequential,
            full_output=True,
            max_rpm=15,
            verbose=True
        )
        
        return crew.kickoff()

def convert_md_to_pdf_xhtml2pdf(file_md, file_pdf):
    """Converte Markdown para PDF usando xhtml2pdf"""
    text_md = load_markdown(file_md)
    if text_md is None:
        return
    
    html_body = markdown2.markdown(text_md)
    style_css = """
    <style>
        body {
            font-family: Arial, Helvetica, sans-serif; 
            font-size: 12pt; 
            line-height: 1.5;
            margin: 20px;
        }
        h1, h2, h3 { color: #333; }
        p { margin-bottom: 10px; }
    </style>
    """
    full_html = f"<html><head>{style_css}</head><body>{html_body}</body></html>"
    
    with open(file_pdf, "wb") as pdf_file:
        pisa_status = pisa.CreatePDF(full_html, dest=pdf_file)
    
    if pisa_status.err:
        print(f"Erro ao gerar PDF: {pisa_status.err}")
    else:
        print(f"PDF gerado com sucesso: {file_pdf}")


# Função auxiliar (já existe no seu código)
def load_markdown(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
            content = content.replace("```markdown", "").replace("```", "")
            return content
    except Exception as e:
        print(f"Erro ao carregar arquivo: {str(e)}")
        return None
    
with st.form("trip_form"):
    st.subheader("Informe os detalhes da sua viagem")
    origem = st.text_input("Origem")
    destino = st.text_input("Destino")
    col1,col2 = st.columns(2)
    with col1:
        data_partida = st.date_input("Data de partida",format="DD/MM/YYYY")
    with col2:
        data_retorno = st.date_input("Data de retorno",format="DD/MM/YYYY")
    interesse = st.text_area("Interesse e preferências", placeholder="Ex: viagem romantica, museus, gastronomia, etc.")
    submitted = st.form_submit_button("Gerar roteiro")

if submitted:
    data_partida_str = data_partida.strftime("%d de %B de %Y")
    data_retorno_str = data_retorno.strftime("%d de %B de %Y")
    #print(data_chegada_str,data_partida_str)
    if not (origem and destino and interesse and data_partida  and data_retorno):
        st.warning("Por favor, preencha todos os campos obrigatórios.")
    else:
      with st.status("Montando seu roteiro...Isso pode levar uns instantes...") as status:
        try:
            # Cria um container para mostrar o resultado
            process_container = st.container(height=300, border=True)
            output_container = process_container.container()

            # Captura a saída do container para que possa ser mostrada no Streamlit
            with capture_output(output_container) as container_content:                
                trip_crew = TripCrew(origem,destino,data_partida_str,data_retorno_str,interesse)                
                result = trip_crew.run()
                
                status.update(label=" Roteiro gerado com sucesso!", state="complete", expanded=False)                
        except Exception as e:            
            status.update(label="Ocorreu um erro", state="error")            
            st.error(f"Erro: {str(e)}")
            st.stop()

      for file_md, file_pdf in files.items():
         convert_md_to_pdf_xhtml2pdf(file_md, os.path.join(output_dir,file_pdf))

      st.toast("Arquivos PDfs salvos no diretório", icon="✅")

      for src_file in files.keys():
        if os.path.exists(src_file):
            shutil.move(src_file, os.path.join(output_dir, src_file))

files_md = [md for md in files if os.path.exists(os.path.join(output_dir, md))]
if len(files_md) == len(files):
   if not submitted:
      st.info("Exibindo relatórios da geração anterior...")
   tab1,tab2,tab3 = st.tabs(["Roteiro de Viagem","Relatório Cidade","Relatório Logística"])
   with tab1:
      st.markdown(load_markdown(os.path.join(output_dir, "roteiro_viagem.md")))
   with tab2:
      st.markdown(load_markdown(os.path.join(output_dir, "relatorio_local.md")))
   with tab3:
      st.markdown(load_markdown(os.path.join(output_dir, "relatorio_logistica.md")))
    
   
      










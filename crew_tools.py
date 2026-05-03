from langchain_tavily import TavilySearch
from langchain_community.tools import DuckDuckGoSearchResults
from crewai.tools import tool

class SearchTools:
   @tool("Pesquisa na web com Tavily")
   def search_tavily(query:str):
      """
      Search the web using Tavily API
      """
      search_tavily = TavilySearch(max_results=4)
      search_result = search_tavily.invoke(query)
      return search_result

   @tool("Pesquisa na web usando DuckDuckGo")
   def search_duckduckgo(query:str):
      """
      Searches web and returns results
      """
      search_web = DuckDuckGoSearchResults(num_results=4,verbose=True)
      return search_web.run(query)
   
class CalculatorTools:
  @tool("Ferramenta para cálculo")
  def calculate(operation):
      """
      Useful to perform any mathematical calculations,
      like sum, minus, multiplication, division, etc.
      The inout to this tool should be a mathematical expression,
      a couple examples are '200*7' our '5000/2*10'
      """

      try:
        return eval(operation)
      except SyntaxError as e:
        return "Sintaxe errada"
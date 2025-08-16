# retrival qa for  making question answer chain 
from langchain.chains import RetrievalQA
# initialize the grop
from langchain_groq import ChatGroq
#fetch the prompt templete
from src.prompt_template import get_anime_prompt


class AnimeRecommender:
    def __init__(self, retriever,api_key:str ,model_name:str):
      # here tempt = creativity
      self.llm = ChatGroq(api_key=api_key,model=model_name,temperature= 0)
      # getting the prompt
      self.prompt = get_anime_prompt()

      #initialize the qa chain 
      self.qa_chain = RetrievalQA.from_chain_type(
          llm= self.llm,
          #stuff means all retrieved documents are “stuffed” together into a single prompt.
          chain_type= "stuff",
          retriever = retriever,
          return_source_documents = True,
          chain_type_kwargs ={"prompt":self.prompt}
        )
      
    def get_recommendations(self,query:str):
       # get the query and storingn the query result  in variable result n returinng
       result = self.qa_chain({"query" :query})
       return result ['result']
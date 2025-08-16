from src.vector_store import VectorStoreBuilder
from src.recommender import AnimeRecommender
from config.config import GROQ_API_KEY,MODEL_NAME
from utils.logger import get_logger
from utils.custom_exception import CustomException
#2.second`logger = get_logger(__name__)`: Initializes a logger to record information and errors during the pipeline's execution.
logger = get_logger(__name__)
# This class orchestrates the entire recommendation process.
class AnimeRecommendationPipeline:
    #This is the constructor. It tries to initialize all the components needed for the pipeline.
    def __init__(self,persist_dir="chroma_db"):
        try:

            logger.info("Intializing Recommdation Pipeline")
           #creates an instance of the VectorStoreBuilder class. The empty string for csv_path signals that the program should load an existing vector store instead of building a new one.
            vector_builder = VectorStoreBuilder(csv_path="" , persist_dir=persist_dir)
             #this Calls a method to load the vector store from the specified directory and converts it into a retriever that can be used to find relevant documents.
            retriever = vector_builder.load_vector_store().as_retriever()
           #Creates an instance of the AnimeRecommender class, passing it the retriever and the necessary API keys and model name.
            self.recommender = AnimeRecommender(retriever,GROQ_API_KEY,MODEL_NAME)

            logger.info("Pipleine intialized sucesfully...")

        except Exception as e:
            logger.error(f"Failed to intialize pipeline {str(e)}")
            raise CustomException("Error during pipeline intialization" , e)
        
    def recommend(self,query:str) -> str:
        try:
            logger.info(f"Recived a query {query}")

            recommendation = self.recommender.get_recommendations(query)

            logger.info("Recommendation generated sucesfulyy...")
            return recommendation
        except Exception as e:
            logger.error(f"Failed to get recommendation {str(e)}")
            raise CustomException("Error during getting recommendation" , e)
        



        
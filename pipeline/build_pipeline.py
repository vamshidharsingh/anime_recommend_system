# file is usde to create a vector store
from  src.data_loader import AnimeDataLoader
from src.vector_store import VectoreStoreBuilder
from dotenv import load_dotenv
from utils.logger import get_logger
from utils.custom_exception import CustomException

load_dotenv()

logger = get_logger(__name__)

def main():
    try:
        logger.info("starting to build pipeline")
        #will work with the input file anime_with_synopsis or data set  and give out file anime_updated
        loader =  AnimeDataLoader("data/anime_with_synopsis.csv" , "data/anime_updated.csv" )

        processed_csv = loader.load_and_process()

        logger.info("DATA loaded and processed.. ")
        # created a vector store builder  asks for csv aloready there stored in processed csv 
        vector_builder = VectoreStoreBuilder(processed_csv)
        vector_builder.build_and_save_vectorstore()

        logger.info("vector store and built successfully")

        logger.info("pipe line built succesfully")
    except Exception as e:
            logger.info(f"failed to execute pipeline{str(e)}")
            raise CustomException("error during pipeline ")
    
if __name__=="__main__":
     main()

import streamlit as st
from pipeline.pipeline import AnimeRecommendationPipeline
from dotenv import load_dotenv

st.set_page_config(page_title = "Anime Recomender" , layout = "wide")

load_dotenv()


#since  thse is primary function we are caching this 
@st.cache_resource
def init_pipeline():
      return AnimeRecommendationPipeline()

#intiializing the piepeline
pipeline = init_pipeline()

st.title("Anime recommender system")

#asking the user inpuit
query = st.text_input("Enter your anime perferecens eg:light hearted anime with school settings")
# if user has entered  the query 
if query:
    with st.spinner("fetching recommendations for you "):
        # we use recommend function of our  pipeline.py file 
        response = pipeline.recommend(query)
        # showing the respinse
        st.markdown("###Recommendations")
        st.write(response)
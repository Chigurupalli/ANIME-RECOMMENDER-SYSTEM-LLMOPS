import streamlit as st
from pipeline.pipeline import AnimeRecommendationPipeline
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="anime recommendor",layout="wide")
load_dotenv()

@st.cache_resource
def init_pipeline():
    return AnimeRecommendationPipeline()

pipeline= init_pipeline()

st.title("Anime Recommender System")

query = st.text_input("Enter your anime preferences eg : light hearted anime with school setting")
if query:
    with st.spinner("fetching recommendation for you..."):
        response = pipeline.recommend(query)
        st.markdown("#### Recommendation")
        st.write(response)

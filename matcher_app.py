import streamlit as st
import json
from openai import OpenAI
import numpy as np
from scipy.spatial.distance import euclidean

client = OpenAI(
    api_key="tpsg-lm61b5eNNHCgj6lcErf79IZfvHY3c3Q",  
        base_url="https://api.metisai.ir/openai/v1"  

)

# Load data
with open('job_opportunities.json', 'r', encoding='utf-8') as f:
    jobs = json.load(f)

with open('resumes.json', 'r', encoding='utf-8') as f:
    resumes = json.load(f)

@st.cache_data
def get_embedding(key_words):
    embeddings = []
    for keyword in key_words:
        try:
            response = client.embeddings.create(
                input=keyword,
                model="text-embedding-3-small",
                encoding_format="float"  
            )
            embeddings.append(response.data[0].embedding)
        except Exception as e:
            st.error(f"error in embadding'{keyword}': {str(e)}")
            continue
    if not embeddings:
        raise ValueError("there is not any embbeding– check your api ith model")
    return np.mean(embeddings, axis=0) 

resume_embeddings = {}
for resume in resumes:
    title = resume['title']
    key_words = resume['key_words']
    try:
        resume_embeddings[title] = get_embedding(key_words)
    except Exception as e:
        st.error(f"error '{title}': {str(e)}")
        continue

st.title("Job and Resume Matching Application")

if not resume_embeddings:
    st.error("error in embedding in resume– check api in metis.")
else:
    st.sidebar.header("Job Opportunities")
    selected_job = None
    selected_title = None
    for job in jobs:
        if st.sidebar.button(f"Select Job: {job['title']}"):
            selected_job = job
            selected_title = job['title']

    if selected_job:
        st.subheader(f"Job Opportunity: {selected_job['title']}")
        
        keywords = ', '.join(selected_job['key_words'])
        st.markdown(f"**Key Words:** {keywords}")
        
        st.markdown(f"**Job Description:** {selected_job['text']}")
        
        try:
            job_embedding = get_embedding(selected_job['key_words'])
            
            distances = []
            for resume_title, res_emb in resume_embeddings.items():
                dist = euclidean(job_embedding, res_emb)
                distances.append((resume_title, dist))
            
            distances.sort(key=lambda x: x[1])
            top_3 = distances[:3]
            
            st.subheader("Top 3 Matched Resumes:")
            for i, (title, score) in enumerate(top_3, 1):
                st.markdown(f"{i}. **{title}**  \n   Similarity Score: {score:.2f} (lower is better)")
        except Exception as e:
            st.error(f"error in operation in matcher: {str(e)} – check api")
    else:
        st.info("please select a job")
#pip install -q openai
#pip install -q streamlit 
#from google.colab import userdata
import os
from openai import OpenAI
from dotenv import load_dotenv
import streamlit as st

load_dotenv()
st.title('AI App')
st.header('Ask me the queries')
api_key = st.secrets["OPENAI_API_KEY"]
OPENAI_API_KEY= os.getenv('OPENAI_API_KEY')
client= OpenAI(api_key=api_key)
prompt=st.text_area('Enter your prompt')
temp= st.slider('Temperature', 0.1,0.5,0.7)
top_samp= st.radio('Top_p',[0.1,0.5,0.8])
stream_op=st.checkbox('Stream Output',{'true','false'})
if st.button('submit'):
  response = client.responses.create(
    model='gpt-4o',
    temperature=temp,
    top_p=top_samp,
    stream=stream_op,
    max_output_tokens=256,
    input= 
        [{'role':'user',
        'content':prompt},
         { 'role':'system',
          'content':""" you're senior AI engineer ,answer as per AI context dont answer out of context"""}
         ]
    
    )
  chunks=[]
  for event in response:
       if event.type == "response.output_text.delta":
         chunks.append(event.delta)
 
 
  chunks_op= "".join(chunks)
  st.write(chunks)
 

import streamlit as st
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
OPENAI_API_KEY=os.getenv("OPENAI_API_KEY")
client= OpenAI(api_key=OPENAI_API_KEY)

st.set_page_config(page_title="My first streamlit app",layout="centered")
st.title("simple chat app")
#with st.form("my_form", clear_on_submit=True):
agent_name=st.sidebar.text_input("Enter your preferedd agrents")
num_slicer= st.slider("Enter the token limit",1,10,1)



user_text = st.text_area("entr ur query")

if st.button("send"):
    
 #   st.session_state.last_text = user_text
 #   st.session_state.query = ""   # clear it
  #  if(st.button("Submit")):
    try:
        
            response= client.chat.completions.create(
            model="gpt-4",
            messages=[{"role":"system","instruction":"you should  answer correct"},
            {"role":"user","content":user_text}]
            )

            reply=response.choices[0].message.content
            st.markdown("AI Response:"+reply)
        #submitted = st.form_submit_button("Submit")
       
#st.button("Submit", on_click=submit)
           
    except Exception as ex:
            print("Error",ex)

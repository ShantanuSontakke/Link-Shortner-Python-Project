import streamlit as st 
import requests 

st.title(" URL Shortener")

url = st.text_input("Enter the URL to shorten") 

if st.button("Shorten URL", type="primary"):
    short_url = requests.get(f'http://tinyurl.com/api-create.php?url={url}').text
    st.success(f"Shortened URL Generated!")

    st.code(short_url)
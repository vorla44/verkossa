import streamlit as st


st.title(" Viestin lähetys FastAPI:lle")

user_input = st.text_input("Kirjoita viesti :")

if st.button("Lähetä"):
    if user_input:
        try:
            text =  user_input
            st.success(f" Kirjoitit: {text}")
        except Exception as e:
            st.error(f" Yhteysvirhe  {e}")
    else:
        st.warning(" Kirjoita ensin viesti ennen lähettämistä.")
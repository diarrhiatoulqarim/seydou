import streamlit as st

a=st.number_input("veuiller entre un nombre")
    
moitie=a/2

if st.button("calculer"):
    st.write(moitie)  
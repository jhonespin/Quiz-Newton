# -*- coding: utf-8 -*-
"""
Created on Fri Mar 13 17:48:44 2026

@author: Lenovo
"""

import streamlit as st
import random

st.title("🚀 Newton Quiz")

if "score" not in st.session_state:
    st.session_state.score = 0
    st.session_state.q = 0

if st.session_state.q < 5:

    m = random.randint(1,5)
    F = random.randint(10,30)
    a = F/m
    
    
## quiero incluir esta pregunta en mi quiz
    st.write(f"Una pelota en estado de reposo se suelta y se deja caer durante 5.")
    respuesta = st.number_input("Cuáles son su velocidad y su posición en ese instante? ")

##    

    st.write(f"Un objeto de masa **{m} kg** recibe una fuerza de **{F} N**")

    respuesta = st.number_input("¿Cuál es la aceleración? (m/s²)", step=0.1)

    if st.button("Responder"):

        if abs(respuesta - a) < 0.2:
            st.success("✅ Correcto!")
            st.session_state.score += 1
        else:
            st.error(f"❌ Incorrecto. La respuesta era {a:.2f}")

        st.session_state.q += 1
        st.rerun()

else:

    st.title("🏁 Quiz terminado")

    st.write(f"Tu puntaje fue: **{st.session_state.score} / 5**")

    if st.session_state.score == 5:
        st.balloons()
        
        
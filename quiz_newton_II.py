# -*- coding: utf-8 -*-
"""
Created on Mon Mar 16 15:10:23 2026

@author: Lenovo
"""

import streamlit as st
    
st.title("Qué sabes de Física-Cinemática?")
st.write("Pregunta No1")
st.write("""
  un cuerpo en la vecindad de la Tierra tiene un peso de **500 N**,
  sería correcto afirmar qué su masa es un valor alrededor de:"
  """)

opcion=st.radio(
    "selecciona una opción:",
    ( "21 kg" , "31 kg", "41 kg", "51 kg")
)     


respuesta = st.number_input("Escribe tu respuesta")

if st.button("Verificar respuesta"):

    if opcion == "51 kg":
        st.success("✅ Correcto. La masa es aproximadamente 51 kg, y la opción más cercana es 40 kg.")
    else:
        st.error("❌ Incorrecto. Recuerda que W = mg.")
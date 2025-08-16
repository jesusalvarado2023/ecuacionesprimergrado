import streamlit as st
import random

st.set_page_config(page_title="Ecuaciones de Primer Grado", page_icon="🧮")

st.title("🧮 Resolución de Ecuaciones de Primer Grado")

# Estado de la app
if "a" not in st.session_state:
    st.session_state.a = random.randint(1, 10)
    st.session_state.b = random.randint(-10, 10)
    st.session_state.c = random.randint(-10, 10)

# Función para generar nueva ecuación
def nueva_ecuacion():
    st.session_state.a = random.randint(1, 10)
    st.session_state.b = random.randint(-10, 10)
    st.session_state.c = random.randint(-10, 10)
    st.session_state.feedback = ""  # Limpia retroalimentación
    st.session_state.respuesta = ""  # Limpia respuesta

# Ecuación actual
a, b, c = st.session_state.a, st.session_state.b, st.session_state.c
st.write(f"Resuelve la ecuación: **{a}x + {b} = {c}**")

# Entrada del usuario
respuesta_usuario = st.text_input("Tu respuesta para x:", key="respuesta")

# Botón verificar
if st.button("✅ Verificar respuesta"):
    try:
        respuesta_usuario = float(respuesta_usuario)
        solucion = (c - b) / a
        if abs(respuesta_usuario - solucion) < 1e-6:
            st.session_state.feedback = "🎉 ¡Correcto! ✅"
        else:
            st.session_state.feedback = f"❌ Incorrecto. La respuesta correcta es **x = {solucion:.2f}**"
    except:
        st.session_state.feedback = "⚠️ Ingresa un número válido."

# Mostrar feedback
if "feedback" in st.session_state:
    st.write(st.session_state.feedback)

# Botón nueva ecuación
if st.button("🔄 Generar nuevo ejercicio"):
    nueva_ecuacion()
    st.experimental_rerun()

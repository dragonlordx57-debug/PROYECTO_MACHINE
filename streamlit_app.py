import streamlit as st
import nltk
from backend.app.procesar_texto import normalizar_y_filtrar, aplicar_stemming
from backend.app.modelo_vectores import buscar_top_por_consulta, recomendacion_completa
from backend.app.main import generar_snippet_mejorado, resaltar_palabras

# Descargar recursos necesarios de NLTK
nltk.download("stopwords")
nltk.download("punkt")

# Título de la aplicación
st.title("UPS Scholar - Búsqueda Inteligente")

# Descripción
st.write("Esta aplicación permite realizar búsquedas inteligentes utilizando un motor de similitud basado en embeddings.")

# Entrada del usuario
query = st.text_input("Introduce tu consulta:")

if st.button("Buscar"):
    if query:
        # Procesar la consulta
        consulta_procesada = normalizar_y_filtrar(query)
        resultados = buscar_top_por_consulta(consulta_procesada, top_k=10)

        # Mostrar resultados
        if resultados:
            for idx, resultado in enumerate(resultados):
                snippet = generar_snippet_mejorado(resultado['texto'], consulta_procesada)
                texto_resaltado = resaltar_palabras(snippet, consulta_procesada)
                st.markdown(f"### Resultado {idx + 1}")
                st.write(texto_resaltado, unsafe_allow_html=True)
        else:
            st.warning("No se encontraron resultados para tu consulta.")
    else:
        st.error("Por favor, introduce una consulta válida.")
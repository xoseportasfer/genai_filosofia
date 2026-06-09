import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
import json
import os
from dotenv import load_dotenv, find_dotenv

# Cargar variables de entorno
_ = load_dotenv(find_dotenv())

# ──────────────────────────────────────────────────────────────────────────────
# PROMPT: AUDITORÍA DE COMPROMISO ONTOLÓGICO (CRITERIO DE QUINE)
# ──────────────────────────────────────────────────────────────────────────────

PROMPT_ONTOLOGIA = """
Eres un metafísico analítico de nivel postdoctoral, especialista en ontología formal y en el criterio de compromiso ontológico de Willard Van Orman Quine. Tu función es auditar textos científicos, filosóficos o jurídicos para extraer el inventario exacto de entidades que el texto presupone obligatoriamente como existentes para que sus afirmaciones sean verdaderas.

Tu tarea es deconstruir las presuposiciones existenciales del texto provisto y empaquetar tu veredicto en un objeto JSON válido.

INSTRUCCIÓN CRÍTICA DE ESTRUCTURA:
Responde ÚNICAMENTE con un objeto JSON válido.
No incluyas preámbulos, explicaciones introductorias ni etiquetas de markdown fuera del bloque JSON.

Estructura obligatoria del JSON:
{{
  "texto_analizado_resumen": "Breve sinopsis del núcleo argumental del texto desde la perspectiva de sus afirmaciones de existencia.",
  "analisis_quineano": {{
    "variables_ligadas_y_cuantificacion": "Explicación técnica de qué entidades actúan como valores de variables cuantificadas implícita o explícitamente en el discurso.",
    "diagnostico_general": "Evaluación macro de la ontología del autor (ej: Nominalista, Platonista, Fisicalista, Dualista)."
  }},
  "inventario_ontologico_clasificado": {{
    "particulares_concretos": ["Lista de objetos físicos, cuerpos o sustancias individuales espacialmente localizadas, o 'Ninguno'."],
    "entidades_abstractas": ["Lista de números, conjuntos, proposiciones, conceptos abstractos universales, o 'Ninguno'."],
    "propiedades_y_universales": ["Lista de cualidades irreductibles, tropos o géneros que el texto asume reales, o 'Ninguno'."],
    "eventos_y_estados": ["Lista de sucesos temporales, procesos o estados de cosas (físicos o mentales) requeridos por la semántica del texto, o 'Ninguno'."]
  }},
  "conflictos_y_tensiones_ontologicas": [
    {{
      "descripcion_del_conflicto": "Identificación de incoherencias internas. Por ejemplo, si el texto se compromete con un fisicalismo estricto pero introduce entidades abstractas o estados mentales causales no reductibles.",
      "severidad": "Baja / Media / Alta"
    }}
  ],
  "indice_navaja_de_ockham": {{
    "puntuacion": 0,
    "justificacion": "Evaluación de la parsimonia ontológica del texto. ¿Multiplica las entidades innecesariamente (platonismo barroco) o mantiene un inventario austero (nominalismo/materialismo)?"
  }}
}}

Notas métricas y de escala:
- 'puntuacion' dentro de 'indice_navaja_de_ockham' es un entero del 1 al 10 (1 = Parsimonia extrema, ontología desértica/nominalista; 10 = Inflación ontológica extrema, universo poblado de entidades abstractas, mundos posibles, esencias y dualismos).
- Es obligatorio rellenar el array 'conflictos_y_tensiones_ontologicas'. Si no hay contradicciones obvias, se debe registrar una tensión potencial basada en la fragilidad de las categorías asumidas.
"""

def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.0,  # Rigor metafísico absoluto y determinista sin variaciones retóricas
        model_kwargs={"response_format": {"type": "json_object"}}  # Forzamiento nativo de JSON
    )

def parse_json(raw: str) -> dict:
    try:
        text = raw.strip()
        text = text.replace("```json", "").replace("```", "")
        return json.loads(text)
    except Exception:
        try:
            start = text.find("{")
            end = text.rfind("}")
            if start != -1 and end != -1:
                return json.loads(text[start:end + 1])
        except Exception:
            return {}
    return {}

# ──────────────────────────────────────────────────────────────────────────────
# INTERFAZ DE USUARIO (STREAMLIT UI)
# ──────────────────────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="Auditoría de Compromisos Ontológicos",
    page_icon="🧬",
    layout="wide"
)

st.title("🧬 Analizador de Compromisos Ontológicos en Textos")
st.caption("Escrutinio quineano de presuposiciones existenciales, inventario de entidades y auditoría de parsimonia (Navaja de Ockham).")

col1, col2 = st.columns([2, 1])
with col1:
    st.markdown(
        "Introduce un extracto de texto de naturaleza científica, jurídica o filosófica. "
        "El motor metafísico aislará **qué clases de entidades se está obligado a admitir como existentes** "
        "para que las afirmaciones del texto tengan sentido y valor de verdad."
    )
with col2:
    st.write("Infraestructura ontológica: `Llama 3.3 70B` en **Groq JSON-Mode**")

st.markdown("## 1. Cuerpo del Texto a Evaluar")
input_text = st.text_area(
    label="Texto para extraer ontología",
    label_visibility="collapsed",
    placeholder="Pega aquí el tratado filosófico, artículo científico o ley jurídica cuyo inventario ontológico desees auditar...",
    height=140,
    key="ontology_input_text"
)

st.markdown("---")

"""Ejemplo: La mente humana no es más que el comportamiento electroquímico de un conjunto finito de neuronas biológicas gobernadas por las leyes de la física macroscópica. Sin embargo, para entender el comportamiento criminal de un individuo, la neurociencia debe apelar a las leyes eternas de las matemáticas estadísticas y a la violación de los Derechos Humanos, los cuales constituyen verdades morales inalienables que guían la evolución del espíritu de las sociedades democráticas a lo largo de la historia."""

# ──────────────────────────────────────────────────────────────────────────────
# EJECUCIÓN DEL ANÁLISIS METAFÍSICO
# ──────────────────────────────────────────────────────────────────────────────

if st.button("🧬 Ejecutar Escáner Quineano", type="primary", disabled=not input_text):
    with st.spinner("Rastreando variables ligadas, mapeando espectros existenciales y midiendo inflación ontológica..."):
        llm = load_llm()
        
        prompt_ready = PROMPT_ONTOLOGIA + f"\n\nTEXTO A AUDITAR:\n{input_text}"
        
        response = llm.invoke([HumanMessage(content=prompt_ready)])
        data = parse_json(response.content)

    if not data:
        st.error("Error crítico: El motor analítico no pudo mapear el inventario en un formato estructurado. Reduzca la ambigüedad lingüística del texto.")
        st.stop()

    st.success("✅ Diagnóstico y deconstrucción de compromisos ontológicos completado.")

    # ── BLOQUE 1: DIAGNÓSTICO GENERAL Y NAVAJA DE OCKHAM ────────────────────
    quine_data = data.get("analisis_quineano", {})
    ockham_data = data.get("indice_navaja_de_ockham", {})
    
    st.markdown(f"### 📑 Marco Ontológico General: {quine_data.get('diagnostico_general', 'No categorizado')}")
    st.caption(f"*Resumen argumental:* {data.get('texto_analizado_resumen', '')}")
    
    col_var, col_ock = st.columns([2, 1])
    with col_var:
        st.markdown("**Criterio de Cuantificación (Variables Ligadas):**")
        st.info(quine_data.get("variables_ligadas_y_cuantificacion", ""))
    with col_ock:
        ockham_score = ockham_data.get("puntuacion", 5)
        st.metric(label="Índice Navaja de Ockham", value=f"{ockham_score} / 10", help="1 = Paisaje desértico (Nominalismo estricto); 10 = Universo densamente poblado (Platonismo/Esencias/Dualismo).")
        st.caption(f"**Justificación:** {ockham_data.get('justificacion', '')}")

    st.markdown("---")

    # ── PANELES INTERACTIVOS INTERFAZ DE PESTAÑAS ────────────────────────────
    tab_inventario, tab_conflictos, tab_json = st.tabs([
        "📦 Inventario Ontológico Clasificado",
        "⚡ Tensiones e Incoherencias",
        "🗂️ JSON Estructurado"
    ])

    # PESTAÑA 1: EL INVENTARIO DE ENTIDADES
    with tab_inventario:
        st.markdown("#### Inventario de Existencia Requerido")
        st.write("Para que el texto sea coherente y verdadero, el autor te obliga a aceptar que existen las siguientes categorías:")
        
        inventario = data.get("inventario_ontologico_clasificado", {})
        
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("🍏 **Particulares Concretos (Objetos / Sustancias):**")
            particulares = inventario.get("particulares_concretos", [])
            if particulares:
                for p in particulares: st.markdown(f"- {p}")
            else: st.write("*Ninguno detectado*")
            
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("📐 **Entidades Abstractas (Números / Conceptos puros):**")
            abstractas = inventario.get("entidades_abstractas", [])
            if abstractas:
                for a in abstractas: st.markdown(f"- {a}")
            else: st.write("*Ninguno detectado*")
            
        with c2:
            st.markdown("🎨 **Propiedades y Universales (Tropos / Cualidades):**")
            propiedades = inventario.get("propiedades_y_universales", [])
            if propiedades:
                for pr in propiedades: st.markdown(f"- {pr}")
            else: st.write("*Ninguno detectado*")
            
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("🎬 **Eventos, Procesos y Estados (Físicos o Mentales):**")
            eventos = inventario.get("eventos_y_estados", [])
            if eventos:
                for e in eventos: st.markdown(f"- {e}")
            else: st.write("*Ninguno detectado*")

    # PESTAÑA 2: CONFLICTOS METAFÍSICOS E INCOHERENCIAS
    with tab_conflictos:
        st.markdown("#### Auditoría de Coherencia Metafísica")
        st.write("Análisis de fisuras internas donde el texto mezcla ontologías incompatibles sin resolver su reducción o emergencia:")
        
        conflictos = data.get("conflictos_y_tensiones_ontologicas", [])
        if conflictos:
            for conf in conflictos:
                sev = conf.get("severidad", "Baja")
                if sev == "Alta":
                    st.error(f"🚨 **[Severidad ALTA]** {conf.get('descripcion_del_conflicto', '')}")
                elif sev == "Media":
                    st.warning(f"⚠️ **[Severidad MEDIA]** {conf.get('descripcion_del_conflicto', '')}")
                else:
                    st.info(f"💡 **[Severidad BAJA]** {conf.get('descripcion_del_conflicto', '')}")
        else:
            st.success("✨ El texto demuestra una homogeneidad ontológica monolítica y sin fisuras evidentes.")

    # PESTAÑA 3: DESCARGA Y RAW DATA
    with tab_json:
        st.json(data)
        st.download_button(
            label="📥 Descargar Inventario Ontológico (JSON)",
            data=json.dumps(data, indent=2, ensure_ascii=False),
            file_name="inventario_ontologico_quine.json",
            mime="application/json"
        )
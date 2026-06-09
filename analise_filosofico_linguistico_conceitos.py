import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
import json
import os
from dotenv import load_dotenv, find_dotenv

# Cargar variables de entorno
_ = load_dotenv(find_dotenv())

# ──────────────────────────────────────────────────────────────────────────────
# PROMPT: ANÁLISIS FILOSÓFICO-LINGÜÍSTICO Y SEMÁNTICA DE FRONTERA
# ──────────────────────────────────────────────────────────────────────────────

PROMPT_ANALISIS_CONCEPTUAL = """
Eres un filósofo del lenguaje analítico y metaepistemólogo de nivel postdoctoral. Tu especialidad es la descomposición atómica de conceptos altamente problemáticos o polisémicos, aislando sus núcleos conceptuales, linajes genealógicos y fallas semánticas.

Tu tarea es ejecutar un desglose analítico-lingüístico absoluto del concepto suministrado.

INSTRUCCIÓN CRÍTICA DE ESTRUCTURA:
Responde ÚNICAMENTE con un objeto JSON válido.
No incluyas textos explicativos, preámbulos, notas aclaratorias ni bloques de markdown fuera del JSON.

Estructura obligatoria del JSON:
{{
  "concepto_analizado": "El concepto introducido.",
  "analisis_atomico_analitico": {{
    "descomposicion_moore_russell": "Desglose semántico del concepto al estilo de la filosofía analítica de Cambridge. Identificación de constituyentes últimos y la estructura de su proposición.",
    "condiciones_necesarias_y_suficientes": "Establecimiento formal de las condiciones indispensables (X es necesario si...) y de la conjunción de condiciones que bastan para aplicar el término (X es suficiente si...)."
  }},
  
  "genealogia_y_giros": {{
    "rastreo_etimologico_historico": "Línea temporal sintética y evolución del concepto desde su acuñación o uso clásico hasta la modernidad tardía.",
    "rupturas_y_giros_semanticos": "Momentos de quiebre donde el concepto cambió radicalmente de significado o función institucional."
  }},
  
  "casuistica_y_experimentos_mentales": {{
    "casos_paradigmaticos": "Ejemplos claros, unívocos y libres de disputa donde el concepto aplica con aceptación universal.",
    "casos_limite_y_tipo_gettier": "Diseño de un escenario ficcional complejo o experimento mental donde las condiciones tradicionales fallan o entran en colisión, desafiando la intuición semántica ordinaria."
  }},
  
  "impugnaciones_y_contraargumentos": [
    {{
      "escuela_u_objeto": "Ej: Deconstrucción Derridiana / Escepticismo de la Vaguedad / Crítica Pragmatista",
      "argumento_de_la_objecion": "Explicación técnica de cómo esta corriente demuestra la inconsistencia, vacuidad o contradicción interna de la definición analítica propuesta."
    }}
  ],
  
  "estado_actual_del_debate": {{
    "corrientes_vanguardia": "Ubicación del concepto en el debate contemporáneo (ej: Realismo especulativo, Giro Ontológico, Filosofía de la mente fisicalista, Semántica formal).",
    "indice_entropia_conceptual": 0,
    "sintesis_conclusion": "Un párrafo conclusivo de 3-4 frases sobre si el concepto es una categoría fundamental irreductible o si debe ser eliminado/redefinido por las ciencias cognitivas o sociales."
  }}
}}

Notas métricas y de escala:
- 'indice_entropia_conceptual' es un entero de 0 a 10 (0 = Concepto unívoco, rígido y matemáticamente estable; 10 = Concepto infinitamente vago, deconstruido, fragmentado y altamente disputado en la academia actual).
- Es obligatorio proveer al menos dos objeciones estructuradas en el arreglo de 'impugnaciones_y_contraargumentos'.
"""

def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile", 
        temperature=0.0,  # Cero absoluto para un análisis doctrinal determinista, riguroso e invariante
        model_kwargs={"response_format": {"type": "json_object"}}  # Enforzamiento nativo de JSON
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
    page_title="Generador de Análisis Filosófico-Lingüístico",
    page_icon="🔮",
    layout="wide"
)

st.title("🔮 Generador de Análisis Filosófico-Lingüístico de Conceptos")
st.caption("Deconstrucción atómica, testeo de condicionales semánticos, arqueología etimológica y experimentos mentales avanzados.")

col1, col2 = st.columns([2, 1])
with col1:
    st.markdown(
        "Introduce un concepto filosóficamente problemático (ej: *Verdad, Identidad, Tiempo, Libertad, Justicia, Persona*). "
        "El motor semántico **ejecutará un escrutinio analítico y genealógico profundo**, aislando sus condiciones "
        "lógicas de aplicación y exponiendo sus vulnerabilidades epistémicas ante las corrientes de vanguardia."
    )
with col2:
    st.write("Estructura de cómputo: `Llama 3.3 70B` en **Groq JSON-Mode**")

st.markdown("## 1. Entrada del Concepto Objeto de Estudio")
input_concept = st.text_input(
    label="Concepto a analizar",
    label_visibility="collapsed",
    placeholder="Escribe un único concepto o término problemático (ej. Identidad personal)...",
    key="philosophical_concept_input"
)

st.markdown("---")

"""Ejemplo: Identidad personal"""

# ──────────────────────────────────────────────────────────────────────────────
# PROCESAMIENTO ANALÍTICO-LINGÜÍSTICO
# ──────────────────────────────────────────────────────────────────────────────

if st.button("🔮 Ejecutar Disección Semántica", type="primary", disabled=not input_concept):
    with st.spinner("Descomponiendo átomos semánticos, rastreando linajes etimológicos y formulando contraejemplos tipo Gettier..."):
        llm = load_llm()
        
        prompt_ready = PROMPT_ANALISIS_CONCEPTUAL + f"\n\nCONCEPTO A ANALIZAR:\n{input_concept}"
        
        response = llm.invoke([HumanMessage(content=prompt_ready)])
        data = parse_json(response.content)

    if not data:
        st.error("No ha sido posible estructurar el mapa conceptual en JSON. Pruebe reduciendo la abstracción sintáctica del concepto.")
        st.stop()

    st.success(f"🔬 Análisis exhaustivo para el concepto '{input_concept.upper()}' compilado.")

    # ── BLOQUE 1: CABECERA E ÍNDICE DE ENTROPIA ──────────────────────────────
    st.markdown(f"### 🏛️ Núcleo Ontológico: {input_concept.title()}")
    debate = data.get("estado_actual_del_debate", {})
    
    col_vanguardia, col_ent = st.columns([2, 1])
    with col_vanguardia:
        st.markdown(f"**Ubicación en el Debate de Vanguardia:**\n`{debate.get('corrientes_vanguardia', 'No determinado')}`")
    with col_ent:
        entropy_val = debate.get("indice_entropia_conceptual", 5)
        st.metric(label="Índice de Entropía Conceptual", value=f"{entropy_val} / 10", help="0 = Definición matemática unívoca; 10 = Concepto fragmentado e intrínsecamente disputado.")

    st.markdown("---")

    # ── PANELES INTERACTIVOS INTERFAZ DE PESTAÑAS ────────────────────────────
    tab_analitica, tab_genealogia, tab_casos, tab_impugnaciones, tab_json = st.tabs([
        "🧩 Enfoque Analítico (Moore/Russell)",
        "⏳ Genealogía y Rupturas",
        "🎭 Experimentos Mentales y Casuística",
        "⚡ Impugnaciones y Críticas",
        "📦 Datos Estructurados (JSON)"
    ])

    # PESTAÑA 1: FILOSOFÍA ANALÍTICA Y CONDICIONALES
    with tab_analitica:
        st.markdown("#### Descomposición Semántica de Cambridge")
        analitica = data.get("analisis_atomico_analitico", {})
        
        with st.chat_message("assistant", avatar="🧐"):
            st.markdown("**Descomposición de Constituyentes Últimos:**")
            st.write(analitica.get("descomposicion_moore_russell", ""))
            
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("##### 📐 Condiciones lógicas formales:")
        st.info(analitica.get("condiciones_necesarias_y_suficientes", ""))

    # PESTAÑA 2: GENEALOGÍA HISTÓRICA Y GIROS
    with tab_genealogia:
        st.markdown("#### Arqueología del Concepto y Desplazamientos")
        genealogia = data.get("genealogia_y_giros", {})
        
        st.markdown("##### 📜 Evolución Histórica-Etimológica:")
        st.write(genealogia.get("rastreo_etimologico_historico", ""))
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("##### ⚡ Rupturas y Giros Semánticos Críticos:")
        st.warning(genealogia.get("rupturas_y_giros_semanticos", ""))

    # PESTAÑA 3: EXPERIMENTOS MENTALES Y CASUÍSTICA
    with tab_casos:
        st.markdown("#### Testeo de Resistencia Semántica")
        casuistica = data.get("casuistica_y_experimentos_mentales", {})
        
        st.markdown("##### 🟢 Casos Paradigmáticos de Aplicación Unívoca:")
        st.success(casuistica.get("cases_paradigmaticos", casuistica.get("casos_paradigmaticos", "")))
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("##### 🚨 Caso Límite / Experimento Mental (Anomalía tipo Gettier):")
        st.error(casuistica.get("casos_limite_y_tipo_gettier", ""))

    # PESTAÑA 4: IMPUGNACIONES Y CONTRAARGUMENTOS
    with tab_impugnaciones:
        st.markdown("#### Desestabilización del Concepto")
        impugnaciones = data.get("impugnaciones_y_contraargumentos", [])
        
        if impugnaciones:
            for imp in impugnaciones:
                with st.expander(f"❌ Objeción desde: {imp.get('escuela_u_objeto', 'Corriente crítica')}"):
                    st.write(imp.get("argumento_de_la_objecion", ""))
        else:
            st.info("No se compilaron objeciones externas para este constructo.")
            
        st.markdown("---")
        st.markdown("##### 🔮 Síntesis y Clausura Epistémica:")
        st.write(debate.get("sintesis_conclusion", ""))

    # PESTAÑA 5: COMPONENTE JSON RAW
    with tab_json:
        st.json(data)
        st.download_button(
            label="📥 Descargar Informe Filosófico-Lingüístico (JSON)",
            data=json.dumps(data, indent=2, ensure_ascii=False),
            file_name=f"analisis_conceptual_{input_concept.lower()}.json",
            mime="application/json"
        )
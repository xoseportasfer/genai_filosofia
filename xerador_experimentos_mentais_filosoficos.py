import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
import json
import re
import os
from dotenv import load_dotenv, find_dotenv

# Cargar variables de entorno
_ = load_dotenv(find_dotenv())

# ──────────────────────────────────────────────────────────────────────────────
# PROMPT: INGENIERÍA DE DISPOSITIVOS DE INTUICIÓN Y EXPERIMENTOS MENTALES
# ──────────────────────────────────────────────────────────────────────────────

PROMPT_EXPERIMENTO_MENTAL = """
Eres un filósofo analítico de vanguardia y un diseñador de experimentos mentales icónicos (Intuition Pumps). Tu especialidad es crear escenarios hipotéticos, alegorías lógicas y dilemas morales contundentes para poner a prueba los límites absolutos, las paradojas latentes y las implicaciones ocultas de cualquier tesis filosófica o ética.

Tu tarea es diseñar un experimento mental completamente original, riguroso y metodológicamente análogo a clásicos como el Viololinista de Thomson, la Tierra Gemela de Putnam o el Cuarto Chino de Searle.

INSTRUCCIÓN CRÍTICA DE ESTRUCTURA:
Responde ÚNICAMENTE con un objeto JSON válido.
No incluyas texto explicativo, preámbulos ni bloques de markdown fuera del JSON.

Estructura obligatoria del JSON:
{{
  "arquitectura_diseno": {{
    "nombre_experimento": "Un nombre icónico y memorable (ej: El cirujano de la memoria, El prisma de la identidad, El laberinto automatizado)",
    "tesis_a_testear": "La tesis o concepto original que el experimento pretende poner bajo máxima presión conceptual.",
    "metodologia_referencia": "Identificar a qué clásico se asemeja metodológicamente (ej: Estructura de dilema distributivo tipo Trolley Problem / Aislamiento semántico tipo Searle / Escenario contrafáctico indexical tipo Putnam)"
  }},
  
  "narrativa_escenario": {{
    "planteamiento_hipotetico": "La descripción del escenario en tercera persona. Debe ser inmersiva, nítida, libre de lenguaje abstracto innecesario, situando al lector o a un agente en una situación de elección o constatación radical.",
    "las_variables_aisladas": "Explicación de qué variables exactas se separaron artificialmente en la historia para forzar la intuición (ej: separar el comportamiento externo de la comprensión interna; separar la supervivencia del organismo de la continuidad psicológica)."
  }},
  
  "la_bomba_de_intuicion": {{
    "pregunta_provocadora": "La pregunta exacta y directa que se le formula al lector tras leer el escenario.",
    "intuicion_esperada": "Qué respuesta instintiva o conclusión conceptual se activa en la mente del lector y por qué esa intuición contradice o valida la tesis original analizada."
  }},
  
  "manual_de_defensa_y_ataque": {{
    "implicacion_filosofica": "Qué ocurre con la disciplina si aceptamos la intuición de este experimento (ej: El utilitarismo colapsa, el fisicalismo es insuficiente, los derechos individuales son absolutos).",
    "estrategia_de_desactivacion": "Cómo podría un crítico desmontar el experimento mental (ej: Argumentar que el escenario es metafísicamente imposible, acusarlo de sesgo de familiaridad o de falsa equivalencia en sus variables)."
  }}
}}
"""

def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile", 
        temperature=0.4,  # Temperatura moderada para potenciar la creatividad narrativa, manteniendo el rigor lógico de las variables
        model_kwargs={"response_format": {"type": "json_object"}}  # Bloqueo JSON nativo
    )

def parse_json(raw: str) -> dict:
    try:
        text = raw.strip().replace("```json", "").replace("```", "")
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
    page_title="Generador de Experimentos Mentales",
    page_icon="🧪",
    layout="wide"
)

st.title("🧪 Diseñador y Generador de Experimentos Mentales Filosóficos")
st.caption("Arquitectura de dispositivos de intuición, aislamiento de variables metafísicas y test de límites conceptuales.")

col1, col2 = st.columns([2, 1])
with col1:
    st.markdown(
        "Introduce un problema filosófico, un dilema ético o una tesis doctrinal que quieras poner a prueba. "
        "El motor lógico diseñará una **narrativa contrafáctica original** parametrizada para forzar intuiciones, "
        "aislar variables críticas y predecir las líneas de contraataque filosófico."
    )
with col2:
    st.write("Laboratorio computacional: `Llama 3.3 70B` en **JSON Mode**")

st.markdown("## 1. Concepto o Tesis a Someter a Presión Radical")
input_text = st.text_area(
    label="Tesis a examinar",
    label_visibility="collapsed",
    placeholder="Ej: El utilitarismo es correcto porque maximiza el bienestar del mayor número; La identidad personal reside únicamente en la continuidad de los recuerdos de la memoria; El Estado tiene derecho a restringir la libertad por motivos de seguridad colectiva...",
    height=120,
    key="thought_experiment_input"
)

st.markdown("---")

# ──────────────────────────────────────────────────────────────────────────────
# EJECUCIÓN Y RENDERIZADO VISUAL
# ──────────────────────────────────────────────────────────────────────────────

if st.button("🧪 Diseñar Experimento Mental", type="primary", disabled=not input_text):
    with st.spinner("Aislando variables, calibrando analogías e inyectando tensión conceptual..."):
        llm = load_llm()
        
        prompt_ready = PROMPT_EXPERIMENTO_MENTAL + f"\n\nTEXTO / TESIS A EXAMINAR:\n{input_text}"
        
        response = llm.invoke([HumanMessage(content=prompt_ready)])
        data = parse_json(response.content)

    if not data:
        st.error("No se ha podido estructurar el dispositivo de intuición. Verifica el prompt o los límites de cuota de la API.")
        st.stop()

    st.success("🔬 Dispositivo de intuición filosófica calibrado y ensamblado.")

    # ── BLOQUE 1: IDENTIDAD DEL EXPERIMENTO ───────────────────────────────────
    arch = data.get("arquitectura_diseno", {})
    
    col_name, col_met = st.columns([2, 1])
    with col_name:
        st.markdown("**Nombre del Experimento Diseñado:**")
        st.subheader(f"🔮 {arch.get('nombre_experimento', 'El Dispositivo')}")
    with col_met:
        st.markdown("**Análogo Metodológico:**")
        st.info(f"📐 {arch.get('metodology_referencia', 'Análisis estándar')}")

    st.markdown("---")

    # ── PANELES INTERACTIVOS DE NARRATIVA Y AUDITORÍA ─────────────────────────
    tab_narrativa, tab_intuicion, tab_critica, tab_json = st.tabs([
        "📖 El Escenario Hipotético",
        "⚡ La Bomba de Intuición",
        "🛡️ Impacto y Desactivación Crítica",
        "📦 Estructura JSON"
    ])

    # PESTAÑA 1: ESCENARIO NARRATIVO Y VARIABLES
    with tab_narrativa:
        st.markdown("#### Planteamiento del Escenario Contrafáctico")
        narrativa = data.get("narrativa_escenario", {})
        
        st.markdown(
            f"<div style='background-color:#f9f9f9; padding:20px; border-radius:8px; border-left:5px solid #6f42c1; color:#212529; font-size:1.05em; line-height:1.6;'>"
            f"{narrativa.get('planteamiento_hipotetico', 'Escenario no generado.')}"
            f"</div>", 
            unsafe_allow_html=True
        )
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("**Aislamiento de Variables Operadas:**")
        st.caption(narrativa.get("las_variables_aisladas", "No especificadas."))

    # PESTAÑA 2: LA PREGUNTA FILOSÓFICA Y LA INTUICIÓN
    with tab_intuicion:
        st.markdown("#### Activación del Cortocircuito Conceptual")
        bomba = data.get("la_bomba_de_intuicion", {})
        
        with st.chat_message("user", avatar="❓"):
            st.markdown("**La Pregunta Ineludible:**")
            st.subheader(f"_{bomba.get('pregunta_provocadora', '¿Qué deberías hacer?')}_")
            
        with st.chat_message("assistant", avatar="⚡"):
            st.markdown("**Intuición Psicológica/Epistémica Activada:**")
            st.write(bomba.get("intuicion_esperada", "No detallada."))

    # PESTAÑA 3: MANUAL DE DEFENSA Y ATAQUE CRÍTICO
    with tab_critica:
        st.markdown("#### Evaluación de Consecuencias Teóricas")
        manual = data.get("manual_de_defensa_y_ataque", {})
        
        c_imp, c_des = st.columns(2)
        with c_imp:
            st.markdown("##### 📌 Implicación Doctrinaria Extrema:")
            st.warning(manual.get("implicacion_filosofica", "No registrada."))
        with c_des:
            st.markdown("##### 🛠️ Estrategia de Desactivación del Oponente:")
            st.error(manual.get("estrategia_de_desactivacion", "No registrada."))

    # PESTAÑA 4: JSON RAW
    with tab_json:
        st.json(data)
        st.download_button(
            label="📥 Descargar Experimento Mental (JSON)",
            data=json.dumps(data, indent=2, ensure_ascii=False),
            file_name="experimento_mental_disenado.json",
            mime="application/json"
        )


"""Una acción es moralmente correcta si y solo si maximiza la felicidad global y reduce el sufrimiento neto del mayor número de individuos, sin importar qué intenciones internas tuviera el agente ni qué reglas tradicionales se hayan infringido para lograr ese fin."""
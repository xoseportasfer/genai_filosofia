import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
import json
import os
from dotenv import load_dotenv, find_dotenv

# Cargar variables de entorno
_ = load_dotenv(find_dotenv())

# ──────────────────────────────────────────────────────────────────────────────
# PROMPT: COMPILADOR METALÓGICO Y FILOSOFÍA ANALÍTICA
# ──────────────────────────────────────────────────────────────────────────────

PROMPT_LOGICA = """
Eres un lógico formal e informal de nivel postdoctoral y catedrático en Filosofía Analítica y Metalógica. Tu peritaje consiste en someter argumentos formulados en lenguaje natural a un despiece axiomático absoluto.

Tu tarea es deconstruir el argumento provisto y empaquetar tu análisis en un objeto JSON válido.

INSTRUCCIÓN CRÍTICA DE ESTRUCTURA:
Responde ÚNICAMENTE con un objeto JSON válido.
No incluyas textos introductorios, preámbulos ni marcas de formato markdown fuera del propio bloque JSON.

Usa sintaxis LaTeX estándar para las expresiones matemáticas dentro de las cadenas del JSON (por ejemplo, "\\\\forall x (P(x) \\\\rightarrow Q(x))", "\\\\neg P \\\\wedge Q"). Duplica las barras invertidas para mantener la validez del JSON.

Estructura obligatoria del JSON:
{{
  "formalizacion_proposicional": "Traducción al cálculo proposicional usando conectivas lógicas (\\\\neg, \\\\wedge, \\\\vee, \\\\rightarrow, \\\\leftrightarrow). Envolver en formato LaTeX.",
  "formalizacion_predicados": "Traducción a lógica de primer orden usando cuantificadores (\\\\forall, \\\\exists), variables y predicados bien definidos. Envolver en formato LaTeX.",
  "diccionario_variables": [
    {{
      "simbolo": "Letra proposicional o predicado (ej: P o P(x))",
      "significado": "Traducción semántica del símbolo en lenguaje natural."
    }}
  ],
  "analisis_operadores_modales": "Identificación detallada de operadores modales presentes (Necesidad \\\\Box, Posibilidad \\\\Diamond), deónticos u operadores de tiempo, detallando ambigüedades de alcance o cuantificadores implícitos.",
  "dictamen_validez_formal": {{
    "es_valido": false,
    "metodo_verificacion": "Deducción Natural / Árboles de Verdad / Tablas Semánticas",
    "demostracion_paso_a_paso": "Demostración sintáctica paso a paso o contraejemplo semántico explícito en caso de invalidez."
  }},
  "evaluacion_logica_informal": {{
    "falacias_detectadas": ["Lista de falacias informales encontradas (ej: Pendiente resbaladiza, Post hoc, Ad hominem, Equívoco) o 'Ninguna'."],
    "analisis_solidez": "Evaluación pragmática de si las premisas son epistémicamente aceptables, verosímiles y suficientes para sostener la conclusión en el contexto real."
  }},
  "metricas_complejidad": {{
    "profundidad_cuantificadores": 0,
    "entropia_argumentativa": "Baja / Media / Alta"
  }}
}}

Notas métricas:
- 'profundidad_cuantificadores' es un entero (0 = Proposicional puro; 1-3 = Grado de anidamiento de cuantificadores).
"""

def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.0,  # Cero absoluto para un cálculo deductivo determinista y sin varianza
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
    page_title="Analizador Metalógico",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 Analizador de Argumentos en Lógica Formal e Informal")
st.caption("Despiece axiomático, formalización matemática de primer orden y auditoría de falacias en lenguaje natural.")

col1, col2 = st.columns([2, 1])
with col1:
    st.markdown(
        "Introduce cualquier razonamiento, silogismo o discurso persuasivo. El motor inferencial "
        "lo traducirá a **notación simbólica estricta**, evaluará su validez deductiva "
        "e identificará las trampas retóricas o falacias informales presentes."
    )
with col2:
    st.write("Infraestructura metalógica: `Llama 3.3 70B` en **Groq JSON-Mode**")

st.markdown("## 1. Argumento en Lenguaje Natural a Evaluar")
input_text = st.text_area(
    label="Argumento a analizar",
    label_visibility="collapsed",
    placeholder="Escribe o pega aquí el argumento completo que deseas someter a escrutinio lógico...",
    height=130,
    key="logic_input_text"
)

st.markdown("---")

"""
Es absolutamente necesario que todos los algoritmos autónomos sean transparentes, porque si un software toma decisiones médicas sin rendir cuentas, tarde o temprano cometerá un error fatal de diagnóstico. Y si los sistemas informáticos empiezan a matar pacientes sin que nadie asuma la culpa, la medicina moderna colapsará por completo y volveremos a la barbarie medieval. Como el software de este hospital específico no muestra su código fuente, es inevitable que destruya la civilización."""

# ──────────────────────────────────────────────────────────────────────────────
# PROCESAMIENTO Y EJECUCIÓN DEL ANÁLISIS
# ──────────────────────────────────────────────────────────────────────────────

if st.button("🧠 Auditar Estructura Lógica", type="primary", disabled=not input_text):
    with st.spinner("Computando tablas de verdad, aislando cuantificadores y rastreando falacias pragmáticas..."):
        llm = load_llm()
        
        prompt_ready = PROMPT_LOGICA + f"\n\nARGUMENTO A ANALIZAR:\n{input_text}"
        
        response = llm.invoke([HumanMessage(content=prompt_ready)])
        data = parse_json(response.content)

    if not data:
        st.error("Error crítico: El motor de inferencia no pudo estructurar el JSON matemático. Intente simplificar la entrada.")
        st.stop()

    st.success("✅ Despiece metalógico completado con éxito.")

    # ── BLOQUE 1: DIAGNÓSTICO DE VALIDEZ Y MÉTRICAS ──────────────────────────
    st.markdown("### 📊 Evaluación de Validez Coherente")
    
    validez_dict = data.get("dictamen_validez_formal", {})
    es_valido = validez_dict.get("es_valido", False)
    
    col_val, col_met = st.columns([2, 1])
    with col_val:
        if es_valido:
            st.success(f"### Estructura Formal: **VÁLIDA** (Vía {validez_dict.get('metodo_verificacion', 'Árboles de Verdad')})")
        else:
            st.error(f"### Estructura Formal: **INVÁLIDA** (Vía {validez_dict.get('metodo_verificacion', 'Árboles de Verdad')})")
    with col_met:
        metricas = data.get("metricas_complejidad", {})
        st.metric(label="Anidamiento de Cuantificadores", value=metricas.get("profundidad_cuantificadores", 0))

    st.markdown("---")

    # ── PANELES INTERACTIVOS INTERFAZ DE PESTAÑAS ────────────────────────────
    tab_formal, tab_operadores, tab_informal, tab_json = st.tabs([
        "𝄜 Formalización y Demostración",
        "🔮 Operadores y Cuantificadores",
        "🗣️ Lógica Informal y Solidez",
        "📦 Datos Crudos (JSON)"
    ])

    # PESTAÑA 1: FORMALIZACIÓN MATEMÁTICA Y PASO A PASO
    with tab_formal:
        st.markdown("#### Traducción Algebraico-Simbólica")
        
        st.markdown("**Cálculo Proposicional (Conectivas base):**")
        st.latex(data.get("formalizacion_proposicional", ""))
        
        st.markdown("**Lógica de Predicados de Primer Orden (FOPL):**")
        st.latex(data.get("formalizacion_predicados", ""))
        
        st.markdown("##### Diccionario de Asignación Semántica:")
        dicc = data.get("diccionario_variables", [])
        if dicc:
            for item in dicc:
                st.markdown(f"• **{item.get('simbolo', '')}**: {item.get('significado', '')}")
                
        st.markdown("---")
        st.markdown("##### Rigor del Cálculo / Justificación de la Inferencia:")
        st.info(validez_dict.get("demostracion_paso_a_paso", ""))

    # PESTAÑA 2: OPERADORES MODALES Y ALCANCE
    with tab_operadores:
        st.markdown("#### Análisis de Operadores Complejos de Alcance")
        st.write("Evaluación de términos modales (necesidad, posibilidad), deónticos (obligación) o cuantificaciones implícitas:")
        st.warning(data.get("analisis_operadores_modales", ""))

    # PESTAÑA 3: LÓGICA INFORMAL Y PRAGMÁTICA DIALÉCTICA
    with tab_informal:
        st.markdown("#### Evaluación de Solidez, Veracidad y Sesgos")
        informal = data.get("evaluacion_logica_informal", {})
        
        st.markdown("**Falacias Informales Detectadas:**")
        falacias = informal.get("falacias_detectadas", [])
        if falacias and falacias[0] != "Ninguna":
            for fal in falacias:
                st.markdown(f"🚨 `{fal}`")
        else:
            st.success("✨ Ninguna falacia informal evidente fue detectada en la estructura de las premisas.")
            
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("**Análisis Crítico de Solidez (Soundness):**")
        st.info(informal.get("analisis_solidez", ""))

    # PESTAÑA 4: COMPONENTE JSON RAW
    with tab_json:
        st.json(data)
        st.download_button(
            label="📥 Descargar Auditoría Lógica (JSON)",
            data=json.dumps(data, indent=2, ensure_ascii=False),
            file_name="auditoria_metalogica.json",
            mime="application/json"
        )
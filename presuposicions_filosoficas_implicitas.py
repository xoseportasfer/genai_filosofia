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
# PROMPT: COMPROMISOS CRÍTICOS Y ARQUEOLOGÍA CONCEPTUAL IMPLÍCITA
# ──────────────────────────────────────────────────────────────────────────────

PROMPT_PRESUPOSICIONES = """
Eres un filósofo analítico experto en Crítica Conceptual, Metafilosofía y Análisis del Discurso Epistémico. Tu peritaje consiste en someter cualquier texto a una deconstrucción profunda para desenterrar, catalogar e interrogar las premisas y compromisos filosóficos invisibles que el autor da por sentados para que sus conclusiones parezcan lógicas.

Tu tarea es ejecutar un examen analítico radical del fragmento suministrado.

INSTRUCCIÓN CRÍTICA DE ESTRUCTURA:
Responde ÚNICAMENTE con un objeto JSON válido.
No incluyas preámbulos, notas al pie, texto introductorio ni bloques de código markdown fuera del objeto JSON.

Estructura obligatoria del JSON:
{{
  "diagnostico_arqueologico": "Un párrafo de 3-4 frases que sintetice la cosmovisión implícita que gobierna el texto. Debe exponer con claridad la agenda intelectual o el paradigma general del que parte el fragmento sin parafrasear superficialmente el contenido.",
  
  "matriz_compromisos": {{
    "metafisico": {{
      "presupuesto_oculto": "Qué asume el texto sobre la naturaleza de la realidad, el ser, el tiempo, la conciencia o la causalidad (ej: Materialismo reduccionista, Dualismo latente, Realismo de entidades, Determinismo nomológico).",
      "linaje_tradicion": "Identificación de corrientes, escuelas o autores que defienden este postulado (ej: Fisicalismo contemporáneo, Atomismo lógico, Tradición cartesiana)."
    }},
    "epistemologico": {{
      "presupuesto_oculto": "Qué asume el texto sobre las condiciones del saber, la validez del método, la verdad y las facultades humanas (ej: Empirismo positivista, Justificacionismo inductivo, Escepticismo metodológico, Pragmatismo epistémico).",
      "linaje_tradicion": "Identificación de corrientes, escuelas o autores que defienden este postulado (ej: Círculo de Viena, Racionalismo crítico popperiano, Pragmatismo americano)."
    }},
    "etico_politico": {{
      "presupuesto_oculto": "Qué asume el texto sobre el origen de las normas, los derechos, los valores morales o la justificación del poder/ley (ej: Utilitarismo de la preferencia, Deontologismo kantiano implícito, Contractualismo, Iuspositivismo).",
      "linaje_tradicion": "Identificación de corrientes, escuelas o autores que defienden este postulado (ej: Utilitarismo clásico, Tradición liberal lockeana, Realismo político maquiavélico)."
    }}
  }},
  
  "auditoria_coherencia_interna": [
    {{
      "vector_analisis": "Ej: Axiomas vs Conclusiones / Epistemología vs Metafísica / Premisas éticas vs Propuestas de acción",
      "estado_coherencia": "Consistente / Tensión Latente / Contradicción Estructural",
      "dictamen_critico": "Explicación detallada de cómo encajan los presupuestos aislados entre sí. Si hay contradicciones, explica por qué las premisas epistemológicas colisionan con las conclusiones ontológicas o políticas del autor."
    }}
  ],
  
  "indicadores_solidez_textual": {{
    "puntuacion_rigor_conceptual": 0,
    "el_punto_ciego": "La presuposición más frágil o injustificada detectada. Si esa premisa oculta se demuestra falsa, todo el andamiaje lógico del texto o propuesta colapsa por completo."
  }}
}}

Notas métricas y de escala:
- 'puntuacion_rigor_conceptual' es un entero de 0 a 10 (0 = Discurso cargado de sesgos, falacias y dogmas autocontradictorios; 10 = Texto analíticamente blindado, con premisas perfectamente alineadas con las conclusiones).
- Es obligatorio rellenar los tres campos de la 'matriz_compromisos' y proveer un mínimo de 2 vectores en 'auditoria_coherencia_interna'.
"""

def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile", 
        temperature=0.0,  # Rigor determinista absoluto e invarianza taxonómica
        model_kwargs={"response_format": {"type": "json_object"}}  # Enforzamiento nativo JSON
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
    page_title="Analizador de Presuposiciones Filosóficas",
    page_icon="🧩",
    layout="wide"
)

st.title("🧩 Analizador de Presuposiciones Filosóficas Implícitas")
st.caption("Arqueología conceptual, deconstrucción dogmática y auditoría de coherencia profunda en discursos contemporáneos.")

col1, col2 = st.columns([2, 1])
with col1:
    st.markdown(
        "Introduce cualquier manifiesto político, dictamen jurídico, editorial periodística o fragmento de un paper científico. "
        "El motor analítico extraerá los **compromisos invisibles** que sustentan el texto, los conectará con sus linajes tradicionales "
        "y diagnosticará si el autor incurre en contradicciones lógicas subterráneas."
    )
with col2:
    st.write("Núcleo computacional: `Llama 3.3 70B` vía **Groq API JSON Mode**")

st.markdown("## 1. Discurso o Documento Objeto de Estudio")
input_text = st.text_area(
    label="Texto a analizar",
    label_visibility="collapsed",
    placeholder="Pega aquí el texto científico, legal, político o periodístico que deseas deconstruir...",
    height=160,
    key="presupositions_input_text"
)

st.markdown("---")

# ──────────────────────────────────────────────────────────────────────────────
# PROCESAMIENTO ANALÍTICO-FILOSÓFICO
# ──────────────────────────────────────────────────────────────────────────────

if st.button("🧩 Deconstruir e Inspeccionar Axiomas", type="primary", disabled=not input_text):
    with st.spinner("Desenterrando axiomas ocultos, mapeando linajes ideológicos y calculando consistencias normativas..."):
        llm = load_llm()
        
        prompt_ready = PROMPT_PRESUPOSICIONES + f"\n\nTEXTO A EXAMINAR:\n{input_text}"
        
        response = llm.invoke([HumanMessage(content=prompt_ready)])
        data = parse_json(response.content)

    if not data:
        st.error("No ha sido posible estructurar la matriz de presuposiciones. Intente reducir la complejidad sintáctica de la entrada.")
        st.stop()

    st.success("✅ Estructura conceptual expuesta con éxito.")

    # ── BLOQUE 1: DIAGNÓSTICO DE LA COSMOVISIÓN ───────────────────────────────
    st.markdown("### 🏛️ Diagnóstico Arqueológico de la Cosmovisión")
    st.info(data.get("diagnostico_arqueologico", "Diagnóstico general no procesado."))
    
    matriz = data.get("matriz_compromisos", {})
    indicadores = data.get("indicadores_solidez_textual", {})
    
    # Métrica de solidez conceptual en la zona superior
    st.markdown("<br>", unsafe_allow_html=True)
    score_val = indicadores.get("puntuacion_rigor_conceptual", 5)
    st.metric(label="Índice de Rigor Conceptual e Invariancia Lógica", value=f"{score_val} / 10")

    st.markdown("---")

    # ── PANELES INTERACTIVOS DE DESGLOSE INTERFAZ ─────────────────────────────
    tab_matriz, tab_coherencia, tab_ciego, tab_json = st.tabs([
        "🗺️ La Matriz de Compromisos (Las 4 Ramas)",
        "⚖️ Auditoría de Coherencia Interna",
        "🚨 El Punto Ciego Crítico",
        "📦 Estructura de Datos (JSON)"
    ])

    # PESTAÑA 1: MATRIZ DE COMPROMISOS FILOSÓFICOS
    with tab_matriz:
        st.markdown("#### Desglose de Premisas Invisibles y Linaje Teórico")
        
        col_meta, col_epist, col_etpol = st.columns(3)
        
        with col_meta:
            st.markdown("##### 🧬 Metafísica u Ontología")
            bloque_m = matriz.get("metafisico", {})
            st.markdown(f"**Presupuesto Oculto:**\n_{bloque_m.get('presupuesto_oculto', 'No detectado')}_")
            st.caption(f"**Linaje / Tradición:** {bloque_m.get('linaje_tradicion', 'No mapeado')}")
            
        with col_epist:
            st.markdown("##### 👁️ Epistemología o Metodología")
            bloque_e = matriz.get("epistemologico", {})
            st.markdown(f"**Presupuesto Oculto:**\n_{bloque_e.get('presupuesto_oculto', 'No detectado')}_")
            st.caption(f"**Linaje / Tradición:** {bloque_e.get('linaje_tradicion', 'No mapeado')}")
            
        with col_etpol:
            st.markdown("##### ⚖️ Ética y Filosofía Política")
            bloque_p = matriz.get("etico_politico", {})
            st.markdown(f"**Presupuesto Oculto:**\n_{bloque_p.get('presupuesto_oculto', 'No detectado')}_")
            st.caption(f"**Linaje / Tradición:** {bloque_p.get('linaje_tradicion', 'No mapeado')}")

    # PESTAÑA 2: AUDITORÍA DE COHERENCIA INTERNA
    with tab_coherencia:
        st.markdown("#### Vectores de Estrés y Consistencia Lógica Interna")
        vectores = data.get("auditoria_coherencia_interna", [])
        
        if vectores:
            for vec in vectores:
                estado = vec.get("estado_coherencia", "Consistente")
                
                if "Contradicción" in estado:
                    badge = "🚨 CONTRADICCIÓN ESTRUCTURAL"
                elif "Tensión" in estado:
                    badge = "🟡 TENSIÓN LATENTE"
                else:
                    badge = "🟢 CONSISTENTE"
                    
                with st.expander(f"🔄 {vec.get('vector_analisis', 'Análisis')} — {badge}"):
                    st.write(vec.get("dictamen_critico", ""))
        else:
            st.info("No se hallaron vectores de consistencia explícitos.")

    # PESTAÑA 3: EL PUNTO CIEGO
    with tab_ciego:
        st.markdown("#### Vulnerabilidad Axiomática Fundamental")
        st.write("Si se remueve o refuta la siguiente presuposición oculta del autor, toda la argumentación, validez y conclusiones del discurso colapsan de inmediato por completo:")
        st.error(f"⚠️ {indicadores.get('el_punto_ciego', 'No determinado.')}")

    # PESTAÑA 4: JSON RAW
    with tab_json:
        st.json(data)
        st.download_button(
            label="📥 Descargar Auditoría de Presuposiciones (JSON)",
            data=json.dumps(data, indent=2, ensure_ascii=False),
            file_name="arqueologia_filosofica.json",
            mime="application/json"
        )


"""
La única manera sensata de gestionar nuestra sociedad hipercompleja es delegar la toma de decisiones macroeconómicas y jurídicas a redes neuronales automatizadas y algoritmos predictivos basados en Big Data. Las opiniones ideológicas, las intuiciones morales y las tradicionales deliberaciones políticas humanas son ineficientes, sesgadas e imposibles de estandarizar. Solo un sistema puramente técnico, que mida los flujos materiales e input-outputs empíricos en tiempo real, puede garantizar de manera objetiva la neutralidad administrativa y maximizar los indicadores de bienestar para el conjunto de la ciudadanía sin interferencias irracionales.
"""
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
# PROMPT: AUDITORÍA EPISTEMOLÓGICA Y CONDICIONES DE JUSTIFICACIÓN
# ───────────────────────────────────────────────── ─────────────────────────────

PROMPT_EPISTEMOLOGIA = """
Eres un filósofo analítico especialista en Epistemología y Teoría del Conocimiento. Tu área de peritaje es evaluar la validez, el alcance y los métodos de justificación de las afirmaciones de conocimiento, enfrentándolas a los problemas escépticos y metodológicos históricos.

Tu tarea es ejecutar un examen crítico absoluto del texto o teoría provista.

INSTRUCCIÓN CRÍTICA DE ESTRUCTURA:
Responde ÚNICAMENTE con un objeto JSON válido.
No incluyas texto explicativo, introducciones ni bloques de markdown fuera del JSON.

Estructura obligatoria del JSON:
{{
  "diagnostico_epistemico": "Un párrafo de 3-4 frases que sintetice la naturaleza de la afirmación, evaluando de forma general su robustez frente al escepticismo radical.",
  
  "tipologia_conocimiento": {{
    "tipo_predominante": "Conocimiento Proposicional (Saber que) / Conocimiento Procedimental (Saber cómo) / Conocimiento por Familiaridad (Conocer un objeto/lugar)",
    "corriente_subyacente": "Empirismo / Racionalismo / Pragmatismo / Confiabilismo / Evidencialismo / Escepticismo",
    "presupuestos_analiticos": "Explicación de qué facultades (razón, percepción, memoria, intuición) u objetos presupone la teoría para considerarse válida."
  }},
  
  "estres_problemas_historicos": [
    {{
      "problema_epistemico": "Problema de Gettier (Creencia verdadera justificada que es azarosa) / Regreso del Justificacionismo (Trilema de Münchhausen) / Dilema del Criterio / Escepticismo Cartesiano / Problema de la Inducción de Hume",
      "nivel_vulnerabilidad": "Inmune / Vulnerable / Neutral",
      "dictamen_logico": "Explicación técnica de cómo la teoría provista colapsa, esquiva o responde ante este desafío epistemológico específico."
    }}
  ],
  
  "analisis_justificacion": {{
    "estructura_justificacion": "Fundacionismo (posee creencias básicas autosuficientes) / Coherentismo (se justifica por su red de relaciones) / Infinitismo / Escepticismo",
    "condiciones_de_verdad": "Qué tendría que ocurrir en el mundo real para que esta afirmación de conocimiento sea un hecho verdadero.",
    "puntuacion_solidez_epistemica": 0
  }}
}}

Notas métricas y de escala:
- 'puntuacion_solidez_epistemica' es un entero de 0 a 10 (0 = Mera opinión o conjetura dogmática sin andamiaje; 10 = Verdad analítica o creencia perfectamente justificada bajo estándares estrictos).
- Es obligatorio mapear los 5 problemas epistemológicos listados en 'estres_problemas_historicos'.
"""

def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile", 
        temperature=0.0,  # Rigor epistémico máximo y repetibilidad analítica
        model_kwargs={"response_format": {"type": "json_object"}}  # Bloqueo nativo JSON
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
    page_title="Evaluador de Teorías del Conocimiento",
    page_icon="👁️",
    layout="wide"
)

st.title("👁️ Evaluador de Teorías del Conocimiento e Inferencia Epistémica")
st.caption("Análisis de condiciones de justificación, tipología del saber y resistencia a los grandes dilemas escépticos.")

col1, col2 = st.columns([2, 1])
with col1:
    st.markdown(
        "Introduce una afirmación de conocimiento (*'Sé que el sol saldrá mañana'*, *'Las verdades matemáticas son independientes de la experiencia'*) o un axioma epistemológico. "
        "El motor lógico la contrastará sistemáticamente con los **cinco grandes problemas de la teoría del conocimiento** y evaluará su estructura de justificación."
    )
with col2:
    st.write("Arquitectura analítica: `Llama 3.3 70B` vía **Groq JSON-Mode**")

st.markdown("## 1. Declaración o Teoría Epistemológica a Auditar")
input_text = st.text_area(
    label="Afirmación de conocimiento",
    label_visibility="collapsed",
    placeholder="Escribe o pega aquí la proposición o marco epistemológico que deseas someter a prueba...",
    height=150,
    key="epistemology_input_text"
)

st.markdown("---")

# ──────────────────────────────────────────────────────────────────────────────
# PROCESAMIENTO LOGÍSTICO-FILOSÓFICO
# ──────────────────────────────────────────────────────────────────────────────

if st.button("👁️ Someter a Prueba Epistémica", type="primary", disabled=not input_text):
    with st.spinner("Evaluando estructuras de justificación y calculando regresos infinitos..."):
        llm = load_llm()
        
        prompt_ready = PROMPT_EPISTEMOLOGIA + f"\n\nTEXTO A ANALIZAR:\n{input_text}"
        
        response = llm.invoke([HumanMessage(content=prompt_ready)])
        data = parse_json(response.content)

    if not data:
        st.error("No se ha podido procesar la auditoría epistémica. Comprueba el formato de entrada o la respuesta de la API.")
        st.stop()

    st.success("✅ Examen epistemológico completado.")

    # ── BLOQUE 1: DIAGNÓSTICO GENERAL Y SOLIDEZ ───────────────────────────────
    st.markdown("### 📊 Veredicto Epistémico y Coordenadas del Saber")
    st.info(data.get("diagnostico_epistemico", "Diagnóstico no disponible."))
    
    tipo_con = data.get("tipologia_conocimiento", {})
    justif_block = data.get("analisis_justificacion", {})
    
    col_t1, col_t2, col_score = st.columns(3)
    with col_t1:
        st.markdown("**Categoría del Saber:**")
        st.subheader(f"`{tipo_con.get('tipo_predominante', 'No determinada')}`")
    with col_t2:
        st.markdown("**Corriente Filosófica:**")
        st.subheader(f"`{tipo_con.get('corriente_subyacente', 'No determinada')}`")
    with col_score:
        score = justif_block.get("puntuacion_solidez_epistemica", 5)
        st.metric(label="Índice de Solidez Epistémica", value=f"{score} / 10")

    st.markdown("---")

    # ── PANELES INTERACTIVOS DE DESGLOSE INTERFAZ ─────────────────────────────
    tab_estres, tab_justificacion, tab_presupuestos, tab_json = st.tabs([
        "🔬 Test de Estrés Escéptico (Los 5 Grandes)",
        "🛠️ Arquitectura de la Justificación",
        "🔮 Presupuestos Ontológicos",
        "📦 Datos Crudos (JSON)"
    ])

    # PESTAÑA 1: LOS 5 GRANDES PROBLEMAS EPISTEMOLÓGICOS
    with tab_estres:
        st.markdown("#### Resistencia a las Quiebras Históricas de la Teoría del Conocimiento")
        problemas = data.get("estres_problemas_historicos", [])
        
        if problemas:
            for prob in problemas:
                vulnerabilidad = prob.get("nivel_vulnerabilidad", "Neutral")
                
                if "Vulnerable" in vulnerabilidad:
                    badge = "🚨 VULNERABLE"
                elif "Inmune" in vulnerabilidad:
                    badge = "🟢 INMUNE"
                else:
                    badge = "🟡 NEUTRAL / SENSIBLE"
                    
                with st.expander(f"⚖️ {prob.get('problema_epistemico', 'Problema')} — {badge}"):
                    st.write(prob.get("dictamen_logico", ""))
        else:
            st.info("No se generó el desglose de estrés de problemas históricos.")

    # PESTAÑA 2: CONDICIONES DE JUSTIFICACIÓN Y VERDAD
    with tab_justificacion:
        st.markdown("#### Anatomía de la Red de Justificación")
        
        st.markdown(f"**Estructura Trilemática:** `{justif_block.get('estructura_justificacion', 'No especificada')}`")
        st.write("Define cómo se encadenan las razones que sostienen la afirmación para evitar el regreso infinito.")
        
        st.markdown("##### 🎯 Condiciones de Verdad de la Propuesta:")
        st.markdown(
            f"<div style='background-color:#e6f9ff; padding:15px; border-radius:5px; color:#004d66; border-left:5px solid #0080ff;'>"
            f"{justif_block.get('condiciones_de_verdad', 'No especificadas.')}"
            f"</div>", 
            unsafe_allow_html=True
        )

    # PESTAÑA 3: PRESUPUESTOS ANALÍTICOS
    with tab_presupuestos:
        st.markdown("#### Facultades Cognitivas Requeridas")
        st.write("Para que esta afirmación opere, el sujeto epistémico debe dar por sentadas las siguientes capacidades cognitivas o realidades:")
        st.warning(tipo_con.get("presupuestos_analiticos", "No registrados."))

    # PESTAÑA 4: COMPONENTE JSON RAW
    with tab_json:
        st.json(data)
        st.download_button(
            label="📥 Descargar Informe Epistemológico (JSON)",
            data=json.dumps(data, indent=2, ensure_ascii=False),
            file_name="auditoria_epistemologica.json",
            mime="application/json"
        )

"""Sé con total certeza que el agua hierve a 100°C siempre y en cualquier lugar debido a que las leyes de la física son universales y constantes, y dado que lo hemos verificado empíricamente en miles de experimentos controlados en el pasado, el futuro necesariamente replicará el mismo comportamiento."""
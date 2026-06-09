import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
import json
import os
from dotenv import load_dotenv, find_dotenv

# Cargar variables de entorno
_ = load_dotenv(find_dotenv())

# ──────────────────────────────────────────────────────────────────────────────
# PROMPT: ANÁLISIS CONCEPTUAL Y TAXONOMÍA DE FILOSOFÍA POLÍTICA
# ──────────────────────────────────────────────────────────────────────────────

PROMPT_CONCEPTOS_POLITICOS = """
Eres un filósofo político analítico y un especialista en Teoría del Discurso Histórico-Conceptual (Begriffsgeschichte). Tu peritaje consiste en someter textos políticos, proclamas ideológicas o borradores constitucionales a un escrutinio minucioso para desenterrar el significado exacto, los sesgos doctrinales y las tensiones internas en el uso de conceptos políticos fundamentales.

Tu tarea es ejecutar un informe analítico absoluto del documento suministrado.

INSTRUCCIÓN CRÍTICA DE ESTRUCTURA:
Responde ÚNICAMENTE con un objeto JSON válido.
No incluyas preámbulos, prefacios, notas al pie ni bloques de markdown fuera del JSON.

Estructura obligatoria del JSON:
{{
  "diagnostico_ideologico_general": "Un párrafo de 3-4 frases que sintetice la matriz ideológica del texto, identificando el marco conceptual dominante y la tradición general en la que se inserta implícita o explícitamente.",
  
  "desglose_conceptos_nucleares": [
    {{
      "concepto": "Libertad / Igualdad / Justicia / Soberanía / Legitimidad / Autoridad / Democracia",
      "definicion_operativa": "Cómo define y usa el texto este concepto específico en la práctica (cuál es su significado semántico real en el fragmento).",
      "tradicion_politica": "Liberalismo (Clásico/Egalitario) / Republicanismo / Comunitarismo / Marxismo-Socialismo / Anarquismo / Fascismo-Autoritarismo",
      "matiz_especifico": "Ej: Concepción de la libertad como no-interferencia (negativa) vs no-dominación (republicana); Justicia como equidad procedimental vs redistribución material."
    }}
  ],
  
  "desacuerdos_conceptuales_esenciales": [
    {{
      "conflicto_semantico": "Los conceptos o visiones del texto que entran en contradicción política encubierta (ej: Soberanía popular radical vs Limitación institucional de la libertad).",
      "analisis_de_tension": "Explicación detallada de por qué estos conceptos reflejan visiones incompatibles del orden político o de la naturaleza humana, generando disputas semánticas (esencialmente controvertidas).",
      "vulnerabilidad_del_discurso": "Cómo debilita esta tensión interna la fuerza argumentativa o constitucional de la propuesta."
    }}
  ],
  
  "auditoria_de_coherencia": {{
    "puntuacion_coherencia_semantica": 0,
    "veredicto_epistemico": "Evaluación definitiva sobre si el texto utiliza la teoría política de manera rigurosa y consistente, o si recurre a un sincretismo retórico e instrumental para camuflar contradicciones."
  }}
}}

Notas métricas y de escala:
- 'puntuacion_coherencia_semantica' es un entero de 0 a 10 (0 = Discurso caótico, demagógico y con quiebras lógicas insalvables; 10 = Ensayo o documento con una coherencia doctrinal interna y conceptual absoluta).
- Es obligatorio extraer y analizar al menos un mínimo de 3 conceptos clave en 'desglose_conceptos_nucleares'.
"""

"""
Exemplo: Nuestra revolución establece que la verdadera justicia social consiste en la abolición radical de los privilegios económicos de las élites, devolviendo la soberanía absoluta al pueblo unido para que mande sin ataduras ni trabas institucionales burguesas. La libertad individual debe subordinarse de forma obligatoria a la voluntad general del Estado protector, ya que no puede existir una auténtica democracia si no se impone primero la igualdad absoluta de condiciones, expropiando los recursos a los acaparadores para distribuirlos colectivamente según el dictamen soberano del comité central electo."""

def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile", 
        temperature=0.0,  # Rigor taxonómico absoluto y determinismo analítico en cero absoluto
        model_kwargs={"response_format": {"type": "json_object"}}  # Enforzamiento nativo de JSON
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
    page_title="Analizador de Conceptos Políticos",
    page_icon="🏛️",
    layout="wide"
)

st.title("🏛️ Analizador de Conceptos Políticos Fundamentales")
st.caption("Escrutinio analítico e histórico de discursos políticos, textos constitucionales y manifiestos doctrinales.")

col1, col2 = st.columns([2, 1])
with col1:
    st.markdown(
        "Introduce el fragmento de una propuesta de ley, preámbulo constitucional, manifiesto de partido o discurso público. "
        "El motor semántico **mapeará la definición operativa de sus nociones nucleares**, las asignará a sus escuelas de origen "
        "y expondrá los desacuerdos conceptuales subyacentes."
    )
with col2:
    st.write("Laboratorio analítico: `Llama 3.3 70B` en **Groq JSON-Mode**")

st.markdown("## 1. Documento o Texto Político a Deconstruir")
input_text = st.text_area(
    label="Texto político a evaluar",
    label_visibility="collapsed",
    placeholder="Pega aquí el discurso, proclama o artículo conceptual que deseas auditar...",
    height=160,
    key="political_concepts_input_text"
)

st.markdown("---")

# ──────────────────────────────────────────────────────────────────────────────
# PROCESAMIENTO FILOSÓFICO-POLÍTICO
# ──────────────────────────────────────────────────────────────────────────────

if st.button("🏛️ Descomponer Discurso e Ideas", type="primary", disabled=not input_text):
    with st.spinner("Decodificando taxonomías doctrinales, aislando variables ideológicas y midiendo consistencias conceptuales..."):
        llm = load_llm()
        
        prompt_ready = PROMPT_CONCEPTOS_POLITICOS + f"\n\nTEXTO POLÍTICO A ANALIZAR:\n{input_text}"
        
        response = llm.invoke([HumanMessage(content=prompt_ready)])
        data = parse_json(response.content)

    if not data:
        st.error("No se ha podido estructurar el análisis conceptual de teoría política. Revise el formato de entrada.")
        st.stop()

    st.success("✅ Examen e historia de las ideas del texto completada.")

    # ── BLOQUE 1: MATRIZ IDEOLÓGICA GENERAL Y MÉTRIQUES ──────────────────────
    st.markdown("### 📊 Diagnóstico y Matriz Ideológica General")
    st.info(data.get("diagnostico_ideologico_general", "Diagnóstico general no disponible."))
    
    auditoria = data.get("auditoria_de_coherencia", {})
    score = auditoria.get("puntuacion_coherencia_semantica", 5)
    st.metric(label="Rigor e Invariancia Coherente de los Conceptos", value=f"{score} / 10")

    st.markdown("---")

    # ── PANELES INTERACTIVOS DE DESGLOSE INTERFAZ ─────────────────────────────
    tab_conceptos, tab_desacuerdos, tab_veredicto, tab_json = st.tabs([
        "🗺️ Anatomía de los Conceptos Extraídos",
        "⚡ Desacuerdos Esenciales Ocultos",
        "⚖️ Veredicto Epistémico y Consistencia",
        "📦 Datos Crudos (JSON)"
    ])

    # PESTAÑA 1: DESGLOSE DE CONCEPTOS NUCLEARES
    with tab_conceptos:
        st.markdown("#### Anatomía Semántica y Tradición de Pensamiento")
        conceptos = data.get("desglose_conceptos_nucleares", [])
        
        if conceptos:
            for con in conceptos:
                with st.chat_message("user", avatar="🏛️"):
                    st.markdown(f"**Concepto:** `{con.get('concepto', 'Concepto')}` — **Doctrina:** `{con.get('tradicion_politica', 'No especificada')}`")
                    st.info(f"**Uso / Definición Operativa:** {con.get('definicion_operativa', '')}")
                    st.caption(f"🎯 **Matiz Conceptual Específico:** {con.get('matiz_especifico', '')}")
        else:
            st.info("No se aislaron de forma explícita conceptos fundamentales en la estructura.")

    # PESTAÑA 2: DESACUERDOS CONCEPTUALES ESENCIALES
    with tab_desacuerdos:
        st.markdown("#### Tensiones Semánticas e Incompatibilidades de Discurso")
        st.write("El motor detectó los siguientes choques de valores donde el significado de un término canibaliza u obscurece la viabilidad del otro:")
        
        desacuerdos = data.get("desacuerdos_conceptuales_esenciales", [])
        if desacuerdos:
            for des in desacuerdos:
                with st.expander(f"⚡ Conflicto: {des.get('conflicto_semantico', 'Tensión')}"):
                    st.error(f"**Análisis de la Tensión Filosófica:**\n{des.get('analisis_de_tension', '')}")
                    st.warning(f"**Vulnerabilidad Estructural del Discurso:**\n{des.get('vulnerabilidad_del_discurso', '')}")
        else:
            st.info("No se aislaron disputas conceptuales encubiertas.")

    # PESTAÑA 3: VEREDICTO DE RIGOR Y SINCRETISMO
    with tab_veredicto:
        st.markdown("#### Evaluación Crítica de Consistencia Doctrinal")
        st.markdown(
            f"<div style='background-color:#f4f6f9; padding:20px; border-radius:6px; color:#1c2d42; border-left:5px solid #4a69bd; font-size:1.05em; line-height:1.6;'>"
            f"<i>{auditoria.get('veredicto_epistemico', 'No registrado.')}</i>"
            f"</div>", 
            unsafe_allow_html=True
        )

    # PESTAÑA 4: COMPONENTE JSON RAW
    with tab_json:
        st.json(data)
        st.download_button(
            label="📥 Descargar Informe de Conceptos Políticos (JSON)",
            data=json.dumps(data, indent=2, ensure_ascii=False),
            file_name="analisis_conceptos_politicos.json",
            mime="application/json"
        )
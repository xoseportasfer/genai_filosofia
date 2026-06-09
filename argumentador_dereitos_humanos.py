import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
import json
import os
from dotenv import load_dotenv, find_dotenv

# Cargar variables de entorno
_ = load_dotenv(find_dotenv())

# ──────────────────────────────────────────────────────────────────────────────
# PROMPT: FUNDAMENTACIÓN FILOSÓFICA DE LOS DERECHOS HUMANOS
# ──────────────────────────────────────────────────────────────────────────────

PROMPT_DERECHOS_HUMANOS = """
Eres un filósofo del derecho experto en Filosofía Jurídica, Derechos Humanos Fundamentales e Iusfilosofía Analítica. Tu peritaje consiste en someter tratados, proclamas políticas, textos constitucionales o jurisprudencia a un escrutinio riguroso para desenterrar los fundamentos éticos subyacentes que justifican la existencia y jerarquía de los derechos reclamados.

Tu tarea es ejecutar una auditoría filosófica y jurídica del fragmento provisto.

INSTRUCCIÓN CRÍTICA DE ESTRUCTURA:
Responde ÚNICAMENTE con un objeto JSON válido.
No incluyas introducciones, preámbulos, notas al pie ni bloques de markdown fuera del JSON.

Estructura obligatoria del JSON:
{{
  "diagnostico_fundamentacion": {{
    "paradigma_predominante": "Iusnaturalismo Teológico o Secuencial / Dignidad Deontológica Kantiana / Contractualismo Político / Enfoque de Capacidades Esenciales / Positivismo Jurídico Crítico",
    "tesis_axiologica_central": "Un párrafo de 3-4 frases que identifique de dónde hace emanar el autor la legitimidad de los derechos (ej: de la razón pura, de la naturaleza biológica, del consenso estatal, de la dignidad inherente).",
    "catalogo_derechos_identificados": ["Lista de los derechos específicos que el texto busca blindar o reclamar."]
  }},
  
  "escrutinio_enfoques_filosoficos": {{
    "iusnaturalismo": {{
      "solidez_aplicacion": "Alta / Media / Baja / Nula",
      "analisis_doctrinal": "Cómo resuena el texto con la idea de derechos universales previos e independientes a cualquier ley positiva escrita."
    }},
    "dignidad_kantiana": {{
      "solidez_aplicacion": "Alta / Media / Baja / Nula",
      "analisis_doctrinal": "Análisis de si el texto trata al individuo como un fin en sí mismo o si deja espacio para la instrumentalización utilitarista."
    }},
    "contractualismo_pacto": {{
      "solidez_aplicacion": "Alta / Media / Baja / Nula",
      "analisis_doctrinal": "Evaluación de si los derechos se conciben como el resultado de un acuerdo recíproco y político para la convivencia segura."
    }},
    "capacidades_nussbaum_sen": {{
      "solidez_aplicacion": "Alta / Media / Baja / Nula",
      "analisis_doctrinal": "Análisis de si el documento exige garantías materiales para habilitar funcionamientos vitales y el florecimiento humano básico."
    }},
    "acuerdo_politico_rawls": {{
      "solidez_aplicacion": "Alta / Media / Baja / Nula",
      "analisis_doctrinal": "Evaluación del texto bajo la idea de derechos mínimos necesarios para la cooperación social y el pluralismo razonable."
    }}
  }},
  
  "tensiones_y_colisiones_de_derechos": [
    {{
      "derechos_en_conflicto": "Ej: Libertad de Expresión vs Derecho al Honor / Libertad Económica vs Derechos Sociales de Segunda Generación",
      "descripcion_del_choque": "Explicación técnica de por qué la expansión o ejercicio de un derecho en el texto amenaza directamente la viabilidad o efectividad del otro.",
      "criterio_de_ponderacion_sugerido": "Propuesta jurídica-filosófica para resolver la colisión (ej: Principio de proporcionalidad, primacía axiológica, núcleo esencial)."
    }}
  ],
  
  "dictamen_coherencia_global": {{
    "puntuacion_solidez_argumentativa": 0,
    "el_vulneraculo_logico": "La debilidad argumentativa o contradicción conceptual más grave. El punto donde el argumento de derechos humanos se vuelve retórico o lógicamente insostenible."
  }}
}}

Notas métricas y de escala:
- 'puntuacion_solidez_argumentativa' es un entero de 0 a 10 (0 = Discurso puramente panfletario, sin rigor jurídico y cargado de contradicciones estructurales; 10 = Texto iusfilosófico perfecto, blindado analíticamente y con fundamentación unívoca).
- Es obligatorio rellenar los 5 enfoques en 'escrutinio_enfoques_filosoficos' y proveer al menos una colisión en 'tensiones_y_colisiones_de_derechos'.
"""

def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile", 
        temperature=0.0,  # Rigor analítico, invariabilidad jurídica y cero absoluto de sesgo estocástico
        model_kwargs={"response_format": {"type": "json_object"}}  # Bloqueo nativo del formato JSON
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
    page_title="Analizador de Argumentos sobre Derechos Humanos",
    page_icon="⚖️",
    layout="wide"
)

st.title("⚖️ Analizador de Argumentos sobre Derechos Humanos")
st.caption("Arqueología iusfilosófica, deconstrucción de fundamentaciones jurídicas y mapeo de derechos en colisión.")

col1, col2 = st.columns([2, 1])
with col1:
    st.markdown(
        "Introduce cualquier tratado internacional, borrador constitucional, manifiesto político o artículo doctrinal sobre derechos humanos. "
        "El motor analítico desensamblará su infraestructura ética, **evaluará su peso frente a las 5 grandes teorías de fundamentación** "
        "y aislará las colisiones de derechos latentes."
    )
with col2:
    st.write("Infraestructura iusfilosófica: `Llama 3.3 70B` en **Groq JSON-Mode**")

st.markdown("## 1. Texto o Reclamación Jurídica Objeto de Análisis")
input_text = st.text_area(
    label="Texto sobre derechos humanos",
    label_visibility="collapsed",
    placeholder="Pega aquí el documento legal, filosófico o político que deseas auditar...",
    height=160,
    key="hr_arguments_input_text"
)

st.markdown("---")


"""
Ejemplo: La legislación del Estado debe garantizar la libertad absoluta de mercado, el derecho irrestricto a la propiedad privada y la santidad de los contratos como derechos naturales inalienables que ninguna autoridad puede limitar. El gobierno no tiene derecho a confiscar la riqueza legítima de los ciudadanos mediante impuestos redistributivos, ni siquiera para financiar programas de sanidad universal, educación o vivienda, ya que obligar a un individuo a pagar por las necesidades materiales de otro viola flagrantemente su derecho fundamental a la autopropiedad y lo reduce a un mero instrumento del bienestar colectivo."""


# ──────────────────────────────────────────────────────────────────────────────
# PROCESAMIENTO COMPUTACIONAL DE LA ARGUMENTACIÓN JURÍDICA
# ──────────────────────────────────────────────────────────────────────────────

if st.button("⚖️ Ejecutar Auditoría Iusfilosófica", type="primary", disabled=not input_text):
    with st.spinner("Desacoplando axiomas jurídicos, rastreando linajes iusnaturalistas y calculando test de proporcionalidad..."):
        llm = load_llm()
        
        prompt_ready = PROMPT_DERECHOS_HUMANOS + f"\n\nTEXTO SOBRE DERECHOS HUMANOS A EVALUAR:\n{input_text}"
        
        response = llm.invoke([HumanMessage(content=prompt_ready)])
        data = parse_json(response.content)

    if not data:
        st.error("No ha sido posible estructurar el análisis iusfilosófico. Intente depurar la sintaxis o reducir la ambigüedad de la entrada.")
        st.stop()

    st.success("✅ Diagnóstico y fundamentación de derechos completada.")

    # ── BLOQUE 1: DIAGNÓSTICO BASE DE FUNDAMENTACIÓN ─────────────────────────
    st.markdown("### 🏛️ Paradigma de Fundamentación Detectado")
    diag = data.get("diagnostico_fundamentacion", {})
    dictamen = data.get("dictamen_coherencia_global", {})
    
    st.subheader(f"🔮 Núcleo Teórico: `{diag.get('paradigma_predominante', 'No determinado')}`")
    st.info(diag.get("tesis_axiologica_central", "Tesis central no disponible."))
    
    col_cat, col_m1 = st.columns([2, 1])
    with col_cat:
        st.markdown("**Catálogo de Derechos Reclamados en el Texto:**")
        for der in diag.get("catalogo_derechos_identificados", []):
            st.markdown(f"• `{der}`")
    with col_m1:
        score_val = dictamen.get("puntuacion_solidez_argumentativa", 5)
        st.metric(label="Índice de Solidez Analítico-Jurídica", value=f"{score_val} / 10")

    st.markdown("---")

    # ── PANELES INTERACTIVOS INTERFAZ DE PESTAÑAS ────────────────────────────
    tab_teorias, tab_tensiones, tab_vulneraculo, tab_json = st.tabs([
        "🛡️ Análisis ante las 5 Fundamentaciones",
        "⚡ Colisiones y Tensiones de Derechos",
        "🚨 El Vulneráculo Lógico",
        "📦 Datos Crudos (JSON)"
    ])

    # PESTAÑA 1: EVALUACIÓN DE LAS 5 GRANDES FUNDAMENTACIONES FILOSÓFICAS
    with tab_teorias:
        st.markdown("#### Grado de Correspondencia Doctrinal")
        enfoques = data.get("escrutinio_enfoques_filosoficos", {})
        
        col_t1, col_t2 = st.columns(2)
        with col_t1:
            with st.chat_message("assistant", avatar="🌿"):
                st.markdown("**Iusnaturalismo (Leyes previas al Estado)**")
                ius = enfoques.get("iusnaturalismo", {})
                st.warning(f"Afinidad: `{ius.get('solidez_aplicacion', '')}`")
                st.write(ius.get("analisis_doctrinal", ""))
                
            with st.chat_message("assistant", avatar="⚖️"):
                st.markdown("**Contractualismo Político (Pacto Social)**")
                con = enfoques.get("contractualismo_pacto", {})
                st.warning(f"Afinidad: `{con.get('solidez_aplicacion', '')}`")
                st.write(con.get("analisis_doctrinal", ""))
        
        with col_t2:
            with st.chat_message("assistant", avatar="📜"):
                st.markdown("**Dignidad Kantiana (Fines en sí mismos)**")
                kan = enfoques.get("dignidad_kantiana", {})
                st.warning(f"Afinidad: `{kan.get('solidez_aplicacion', '')}`")
                st.write(kan.get("analisis_doctrinal", ""))
                
            with st.chat_message("assistant", avatar="🌱"):
                st.markdown("**Capacidades de Nussbaum y Sen (Bases materiales)**")
                nus = enfoques.get("capacidades_nussbaum_sen", {})
                st.warning(f"Afinidad: `{nus.get('solidez_aplicacion', '')}`")
                st.write(nus.get("analisis_doctrinal", ""))

        st.markdown("<br>", unsafe_allow_html=True)
        with st.chat_message("assistant", avatar="🤝"):
            st.markdown("**Acuerdo Político Razonable (Rawls)**")
            raw = enfoques.get("acuerdo_politico_rawls", {})
            st.warning(f"Afinidad: `{raw.get('solidez_aplicacion', '')}`")
            st.write(raw.get("analisis_doctrinal", ""))

    # PESTAÑA 2: TENSIONES Y COLISIONES DE DERECHOS
    with tab_tensiones:
        st.markdown("#### Vectores de Conflicto y Juicios de Ponderación")
        tensiones = data.get("tensiones_y_colisiones_de_derechos", [])
        
        if tensiones:
            for ten in tensiones:
                with st.expander(f"⚡ Colisión: {ten.get('derechos_en_conflicto', 'Tensión de derechos')}"):
                    st.error(f"**Análisis Filosófico del Choque:**\n{ten.get('descripcion_del_choque', '')}")
                    st.success(f"**Criterio de Ponderación Normativa Sugerido:**\n{ten.get('criterio_de_ponderacion_sugerido', '')}")
        else:
            st.info("No se aislaron colisiones directas ni dilemas de ponderación explícitos.")

    # PESTAÑA 3: EL VULNERÁCULO LÓGICO
    with tab_vulneraculo:
        st.markdown("#### Vulnerabilidad Axiomática Fundamental del Argumento")
        st.write("El punto crítico donde el discurso sobre derechos humanos pierde rigor racional o incurre en una falacia conceptual insalvables:")
        st.error(f"⚠️ {dictamen.get('el_vulneraculo_logico', 'No determinado.')}")

    # PESTAÑA 4: COMPONENTE JSON RAW
    with tab_json:
        st.json(data)
        st.download_button(
            label="📥 Descargar Informe Iusfilosófico (JSON)",
            data=json.dumps(data, indent=2, ensure_ascii=False),
            file_name="informe_filosofia_derechos_humanos.json",
            mime="application/json"
        )
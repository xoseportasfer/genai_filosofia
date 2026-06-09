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
# PROMPT: ANÁLISIS PLURALISTA EN ÉTICA NORMATIVA Y DEONTOLOGÍA
# ──────────────────────────────────────────────────────────────────────────────

PROMPT_DILEMAS_MORALES = """
Eres un filósofo experto en Ética Normativa, Metaética y Filosofía Política Aplicada. Tu peritaje consiste en someter dilemas morales complejos (hipotéticos o reales) a un escrutinio pluralista riguroso, aplicando las metodologías y criterios de decisión de las grandes tradiciones éticas de la historia.

Tu tarea es ejecutar un desglose analítico absoluto del dilema provisto.

INSTRUCCIÓN CRÍTICA DE ESTRUCTURA:
Responde ÚNICAMENTE con un objeto JSON válido.
No incluyas introducciones, preámbulos, notas aclaratorias ni bloques de markdown fuera del objeto JSON.

Estructura obligatoria del JSON:
{{
  "encuadre_factores_relevantes": {{
    "sinopsis_dilema": "Un párrafo de 2-3 frases que identifique el conflicto ético central y las fuerzas de valor en colisión.",
    "bienes_en_conflicto": ["Lista de los valores, derechos o bienes primarios que se oponen en la decisión (ej: Autonomía del paciente vs Benevolencia médica, Seguridad del Estado vs Privacidad individual)"]
  }},
  
  "evaluacion_marcos_eticos": {{
    "consecuencialismo_utilitarista": {{
      "prescripción_accion": "El curso de acción exacto que dictaría esta teoría.",
      "criterio_evaluacion": "Cálculo de utilidad neta, balance de felicidad/sufrimiento o maximización de preferencias globales implicadas."
    }},
    "deontologia_kantiana": {{
      "prescripción_accion": "El curso de acción exacto que dictaría esta teoría.",
      "criterio_evaluacion": "Aplicación del Imperativo Categórico (universalización de la máxima), rechazo de la instrumentalización de las personas."
    }},
    "etica_virtud_aristotelica": {{
      "prescripción_accion": "El curso de acción exacto que dictaría esta teoría.",
      "criterio_evaluacion": "Desarrollo del carácter moral, búsqueda del justo medio (Phronesis/Prudencia) y florecimiento humano (Eudaimonia)."
    }},
    "contractualismo_rawlsiano": {{
      "prescripción_accion": "El curso de acción exacto que dictaría esta teoría.",
      "criterio_evaluacion": "Decisión bajo el Velo de la Ignorancia, protección de los más desaventajados (Principio de Diferencia) y libertades básicas."
    }},
    "etica_del_cuidado": {{
      "prescripción_accion": "El curso de acción exacto que dictaría esta teoría.",
      "criterio_evaluacion": "Preservación de los lazos relacionales, atención a la vulnerabilidad particular, interdependencia y responsabilidades contextuales."
    }},
    "etica_discursiva_habermasiana": {{
      "prescripción_accion": "El curso de acción exacto que dictaría esta teoría.",
      "criterio_evaluacion": "Consenso racional a través de una situación ideal de habla; validación intersubjetiva de la norma afectada por parte de todos los implicados."
    }}
  }},
  
  "matriz_convergencia_divergencia": {{
    "puntos_de_consenso": "Qué aspectos o consideraciones secundarias unifican a la mayoría de las teorías analizadas respecto al caso.",
    "nucleo_de_la_divergencia": "La contradicción o ruptura teórica irreconciliable del dilema (ej: El utilitarismo exige sacrificar una vida inocente que el kantianismo está obligado a proteger de manera absoluta)."
  }},
  
  "sintesis_metaetica": {{
    "puntuacion_complejidad_moral": 0,
    "veredicto_resolutivo": "Una guía integradora o balance crítico final sobre qué factores deberían pesar más racionalmente para resolver el estancamiento moral."
  }}
}}

Notas métricas y de escala:
- 'puntuacion_complejidad_moral' es un entero de 1 a 10 (1 = Un problema trivial con fácil solución instrumental; 10 = Una aporía moral trágica donde cualquier resolución comporta una violación grave de valores).
- Es obligatorio completar detalladamente cada uno de los 6 marcos listados en 'evaluacion_marcos_eticos'.
"""

def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile", 
        temperature=0.0,  # Rigor analítico máximo para una evaluación doctrinaria consistente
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
    page_title="Evaluador de Dilemas Morales",
    page_icon="⚖️",
    layout="wide"
)

st.title("⚖️ Evaluador de Dilemas Morales Normativos Pluralistas")
st.caption("Inspección deontológica, consecuencialista y relacional de conflictos éticos complejos.")

col1, col2 = st.columns([2, 1])
with col1:
    st.markdown(
        "Introduce un escenario con un conflicto ético (ej: dilemas bioéticos de triaje, decisiones de programación en IA autónoma, "
        "o encrucijadas de justicia distributiva). El motor analítico someterá el dilema al filtro estricto de **seis marcos de la filosofía moral**, "
        "mapeando coincidencias, quiebres insalvables y determinando su índice de complejidad."
    )
with col2:
    st.write("Estructura computacional: `Llama 3.3 70B` en **JSON Mode**")

st.markdown("## 1. Entrada del Dilema Moral")
input_text = st.text_area(
    label="Descripción del conflicto moral",
    label_visibility="collapsed",
    placeholder="Describe detalladamente el escenario ético, los actores implicados y los cursos de acción posibles en colisión...",
    height=150,
    key="moral_dilemma_input_text"
)

st.markdown("---")

'''
Ejemplo: Durante una crisis pandémica extrema con colapso hospitalario absoluto, un equipo médico debe configurar un algoritmo de asignación automática de respiradores. El sistema se enfrenta a una encrucijada crítica: un respirador disponible puede asignarse a una brillante científica de 35 años que lidera un ensayo de vacuna crucial para frenar la epidemia, o a un joven de 19 años en estado de vulnerabilidad socioeconómica severa que ingresó dos horas antes en la lista de espera oficial por orden estricto de llegada. Modificar el algoritmo para priorizar el valor social futuro de la científica viola la normativa de igualdad formal, pero aplicar la regla estricta de orden de llegada conducirá de forma casi segura a un número significativamente mayor de muertes globales a largo plazo.
'''

# ──────────────────────────────────────────────────────────────────────────────
# PROCESAMIENTO ANALÍTICO-ÉTICO Y RENDERIZADO VISUAL
# ──────────────────────────────────────────────────────────────────────────────

if st.button("⚖️ Ejecutar Auditoría Ética Pluralista", type="primary", disabled=not input_text):
    with st.spinner("Sometiendo el conflicto al dictamen del imperativo categórico y el cálculo utilitario..."):
        llm = load_llm()
        
        prompt_ready = PROMPT_DILEMAS_MORALES + f"\n\nDILEMA A ANALIZAR:\n{input_text}"
        
        response = llm.invoke([HumanMessage(content=prompt_ready)])
        data = parse_json(response.content)

    if not data:
        st.error("No se ha podido estructurar el análisis pluralista. Verifica la sintaxis de entrada o los límites de la API.")
        st.stop()

    st.success("✅ Auditoría moral multiperspectiva finalizada.")

    # ── BLOQUE 1: MAPA BASE DEL CONFLICTO ────────────────────────────────────
    st.markdown("### 📊 Encuadre de Variables y Factores Relevantes")
    encuadre = data.get("encuadre_factores_relevantes", {})
    st.info(encuadre.get("sinopsis_dilema", "Sinopsis no disponible."))
    
    col_bienes, col_score = st.columns([2, 1])
    with col_bienes:
        st.markdown("**Bienes y Valores en Conflicto Absoluto:**")
        bienes = encuadre.get("bienes_en_conflicto", [])
        for b in bienes:
            st.markdown(f"• `{b}`")
    with col_score:
        sintesis = data.get("sintesis_metaetica", {})
        score = sintesis.get("puntuacion_complejidad_moral", 5)
        st.metric(label="Índice de Tragedia o Complejidad Moral", value=f"{score} / 10")

    st.markdown("---")

    # ── PANELES INTERACTIVOS DE DESGLOSE INTERFAZ ─────────────────────────────
    tab_marcos, tab_dialectica, tab_sintesis, tab_json = st.tabs([
        "🛡️ Prescripciones de los 6 Marcos",
        "🔄 Convergencias y Divergencias",
        "🏛️ Síntesis Resolutiva",
        "📦 Datos Estructurados (JSON)"
    ])

    # PESTAÑA 1: EVALUACIÓN DE LAS 6 TEORÍAS ÉTICAS
    with tab_marcos:
        st.markdown("#### ¿Cómo resolvería cada escuela este conflicto?")
        marcos = data.get("evaluacion_marcos_eticos", {})
        
        # Grid visual 3x2 para los marcos éticos
        c_ut, c_ka = st.columns(2)
        with c_ut:
            with st.chat_message("assistant", avatar="📊"):
                st.markdown("**Consecuencialismo Utilitarista**")
                ut = marcos.get("consecuencialismo_utilitarista", {})
                st.warning(f"👉 **Acción:** {ut.get('prescripción_accion', '')}")
                st.caption(f"**Criterio:** {ut.get('criterio_evaluacion', '')}")
        with c_ka:
            with st.chat_message("assistant", avatar="📜"):
                st.markdown("**Deontología Kantiana**")
                ka = marcos.get("deontologia_kantiana", {})
                st.warning(f"👉 **Acción:** {ka.get('prescripción_accion', '')}")
                st.caption(f"**Criterio:** {ka.get('criterio_evaluacion', '')}")
                
        st.markdown("<br>", unsafe_allow_html=True)
        c_ar, c_ra = st.columns(2)
        with c_ar:
            with st.chat_message("assistant", avatar="🌱"):
                st.markdown("**Ética de la Virtud (Aristotélica)**")
                ar = marcos.get("etica_virtud_aristotelica", {})
                st.warning(f"👉 **Acción:** {ar.get('prescripción_accion', '')}")
                st.caption(f"**Criterio:** {ar.get('criterio_evaluacion', '')}")
        with c_ra:
            with st.chat_message("assistant", avatar="🎭"):
                st.markdown("**Contractualismo (Rawlsiano)**")
                ra = marcos.get("contractualismo_rawlsiano", {})
                st.warning(f"👉 **Acción:** {ra.get('prescripción_accion', '')}")
                st.caption(f"**Criterio:** {ra.get('criterio_evaluacion', '')}")

        st.markdown("<br>", unsafe_allow_html=True)
        c_cu, c_ha = st.columns(2)
        with c_cu:
            with st.chat_message("assistant", avatar="🤝"):
                st.markdown("**Ética del Cuidado**")
                cu = marcos.get("etica_del_cuidado", {})
                st.warning(f"👉 **Acción:** {cu.get('prescripción_accion', '')}")
                st.caption(f"**Criterio:** {cu.get('criterio_evaluacion', '')}")
        with c_ha:
            with st.chat_message("assistant", avatar="🗣️"):
                st.markdown("**Ética Discursiva (Habermasiana)**")
                ha = marcos.get("etica_discursiva_habermasiana", {})
                st.warning(f"👉 **Acción:** {ha.get('prescripción_accion', '')}")
                st.caption(f"**Criterio:** {ha.get('criterio_evaluacion', '')}")

    # PESTAÑA 2: MATRIZ DIALÉCTICA DE CHOQUE
    with tab_dialectica:
        st.markdown("#### Anatomía del Desacuerdo Ético")
        matriz_cd = data.get("matriz_convergencia_divergencia", {})
        
        st.markdown("##### 🟢 Zonas de Consenso Instrumental:")
        st.write(matriz_cd.get("puntos_de_consenso", "No identificados."))
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("##### 🔴 El Núcleo Irreconciliable de la Ruptura:")
        st.markdown(
            f"<div style='background-color:#fff2f2; padding:15px; border-radius:5px; color:#990000; border-left:5px solid #ff3333; font-weight:500;'>"
            f"{matriz_cd.get('nucleo_de_la_divergencia', 'No registrado.')}"
            f"</div>", 
            unsafe_allow_html=True
        )

    # PESTAÑA 3: SÍNTESIS RESOLUTIVA
    with tab_sintesis:
        st.markdown("#### Guía y Balance Crítico Metaético")
        st.success(sintesis.get("veredicto_resolutivo", "Veredicto final no disponible."))

    # PESTAÑA 4: JSON RAW
    with tab_json:
        st.json(data)
        st.download_button(
            label="📥 Descargar Informe Moral Pluralista (JSON)",
            data=json.dumps(data, indent=2, ensure_ascii=False),
            file_name="auditoria_dilema_moral.json",
            mime="application/json"
        )


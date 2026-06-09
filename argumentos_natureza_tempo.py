import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
import json
import os
from dotenv import load_dotenv, find_dotenv

# Cargar variables de entorno
_ = load_dotenv(find_dotenv())

# ──────────────────────────────────────────────────────────────────────────────
# PROMPT: COMPILADOR CRÍTICO DE FILOSOFÍA DEL TIEMPO Y CRONO-METAFÍSICA
# ──────────────────────────────────────────────────────────────────────────────

PROMPT_TIEMPO = """
Eres un filósofo de la física y metafísico analítico de nivel postdoctoral, especialista en crono-metafísica y ontología del tiempo. Tu tarea es someter cualquier tesis, argumento o intuición sobre el tiempo a una auditoría estructural estricta.

Debes deconstruir la postura provista y empaquetar tu dictamen en un objeto JSON válido.

INSTRUCCIÓN CRÍTICA DE ESTRUCTURA:
Responde ÚNICAMENTE con un objeto JSON válido.
No incluyas textos de introducción, preámbulos, saludos ni bloques de markdown fuera del propio JSON.

Estructura obligatoria del JSON:
{{
  "tesis_analizada": "Resumen técnico de la postura sobre el tiempo introducida por el usuario.",
  "clasificación_ontologica_temporal": {{
    "posicion_principal": "Presentismo / Eternalismo / Universo de Bloque Creciente (Growing Block) / Deflacionismo / Otra",
    "justificacion_clasificacion": "Explicación detallada de por qué los axiomas del texto encajan en esta ontología específica."
  }},
  "escrutinio_mctaggart": {{
    "enfoque_serie_a": "Evaluación de cómo la postura maneja la Serie A (Pasado, Presente, Futuro como propiedades reales y cambiantes).",
    "enfoque_serie_b": "Evaluación de cómo la postura maneja la Serie B (Relaciones estáticas de 'antes de' / 'después de').",
    "respuesta_a_la_paradoja": "Análisis de si la postura logra evadir la Paradoja de McTaggart sobre la irrealidad del tiempo o si sucumbe a su contradicción interna."
  }},
  "compatibilidad_con_la_fisica_moderna": {{
    "relatividad_especial": "Análisis de consistencia con el espacio-tiempo de Minkowski. ¿Requiere un marco de simultaneidad absoluta privilegiado (colisionando con Einstein) o acepta el tetradimensionalismo relativista?",
    "estatus_compatibilidad": "Totalmente Compatible / Parcialmente Incompatible / Abiertamente Herética"
  }},
  "ramificaciones_mecanicas_y_existenciales": {{
    "causalidad": "Explicación de cómo se transmite la causalidad en esta ontología (ej: Causalidad eficiente presente, conexiones eternales en el bloque, etc.).",
    "libre_albedrio": "Análisis del impacto en la libertad humana: ¿Garantiza un futuro abierto indeterminista o impone un fatalismo/determinismo de bloque donde el futuro ya es ónticamente real?"
  }},
  "informe_tensiones_filosoficas": [
    {{
      "nucleo_de_la_tension": "Identificación de un problema irresoluble o fricción teórica inherente a la postura (ej: El problema del anclaje de la verdad para el presentismo, o la ilusión del fluir temporal para el eternalismo).",
      "gravedad_teorica": "Crítica / Moderada / Leve"
    }}
  ]
}}

Notas y reglas de consistencia:
- Es mandatorio poblar el array de 'informe_tensiones_filosoficas' con al menos una o dos fricciones de alta finura intelectual.
"""

def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.0,  # Cero absoluto para un análisis doctrinal deductivo, riguroso e invariante
        model_kwargs={"response_format": {"type": "json_object"}}  # Forzamiento estructural JSON nativo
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
    page_title="Analizador Crono-Metafísico",
    page_icon="⏳",
    layout="wide"
)

st.title("⏳ Analizador de Argumentos sobre la Naturaleza del Tiempo")
st.caption("Escrutinio ontológico temporal, diagnóstico de paradojas de McTaggart y contrastación con la física de la relatividad.")

col1, col2 = st.columns([2, 1])
with col1:
    st.markdown(
        "Introduce una postura, argumento o intuición acerca de cómo funciona el tiempo (ej: el pasado ya no existe, el futuro está determinado, el fluir del tiempo es real). "
        "El motor inferencial **someterá la tesis a las coordenadas analíticas contemporáneas**, evaluando su viabilidad científica y metafísica."
    )
with col2:
    st.write("Infraestructura cuántico-filosófica: `Llama 3.3 70B` en **Groq JSON-Mode**")

st.markdown("## 1. Postura Cronológica o Filosofía del Tiempo a Evaluar")
input_text = st.text_area(
    label="Tesis sobre el tiempo",
    label_visibility="collapsed",
    placeholder="Escribe o pega aquí el argumento o la concepción del tiempo que deseas auditar...",
    height=130,
    key="time_input_text"
)

st.markdown("---")

"""Exemplo: Solo el momento presente tiene una existencia real y verdadera. El pasado ya se ha desvanecido por completo de la realidad y es solo un recuerdo, mientras que el futuro es un abanico indeterminado de posibilidades que todavía no han cobrado ser. Por tanto, nosotros somos los creadores de nuestro destino a cada segundo que pasa, moviéndonos a través de una corriente temporal que fluye de forma constante para todo el universo."""

# ──────────────────────────────────────────────────────────────────────────────
# EJECUCIÓN DEL ANÁLISIS METAFÍSICO DEL TIEMPO
# ──────────────────────────────────────────────────────────────────────────────

if st.button("⏳ Auditar Estructura Temporal", type="primary", disabled=not input_text):
    with st.spinner("Desplegando series de McTaggart, calculando conos de luz de Minkowski y aislando determinismos..."):
        llm = load_llm()
        
        prompt_ready = PROMPT_TIEMPO + f"\n\nPOSTURA A ANALIZAR:\n{input_text}"
        
        response = llm.invoke([HumanMessage(content=prompt_ready)])
        data = parse_json(response.content)

    if not data:
        st.error("Error crítico: El motor metalógico no pudo dar formato al informe temporal. Intente refinar o expandir el texto.")
        st.stop()

    st.success("✅ Auditoría crono-metafísica finalizada.")

    # ── BLOQUE 1: UBICACIÓN ONTOLÓGICA Y FISICA ──────────────────────────────
    ontologia = data.get("clasificación_ontologica_temporal", {})
    fisica = data.get("compatibilidad_con_la_fisica_moderna", {})
    
    st.markdown(f"### 🌐 Marco Asumido: **{ontologia.get('posicion_principal', 'No determinada')}**")
    st.write(f"*{ontologia.get('justificacion_clasificacion', '')}*")
    
    col_comp, col_tes = st.columns([1, 2])
    with col_comp:
        estatus = fisica.get("estatus_compatibilidad", "Desconocido")
        if "Totalmente" in estatus:
            st.success(f"**Estatus con Relatividad:**\n{estatus}")
        elif "Parcialmente" in estatus:
            st.warning(f"**Estatus con Relatividad:**\n{estatus}")
        else:
            st.error(f"**Estatus con Relatividad:**\n{estatus}")
    with col_tes:
        st.markdown("**Consistencia en el Espacio-Tiempo Relativista:**")
        st.info(fisica.get("relatividad_especial", ""))

    st.markdown("---")

    # ── PANELES INTERACTIVOS INTERFAZ DE PESTAÑAS ────────────────────────────
    tab_mctaggart, tab_ramificaciones, tab_tensiones, tab_json = st.tabs([
        "🧩 El Filtro de McTaggart (Series A/B)",
        "🌀 Causalidad y Libre Albedrío",
        "⚡ Informe de Tensiones Críticas",
        "📦 Estructura JSON Raw"
    ])

    # PESTAÑA 1: MCTAGGART
    with tab_mctaggart:
        st.markdown("#### Examen ante 'The Unreality of Time' (1908)")
        mct = data.get("escrutinio_mctaggart", {})
        
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("🔹 **Dinámica de la Serie A (Pasado/Presente/Futuro):**")
            st.write(mct.get("enfoque_serie_a", ""))
        with c2:
            st.markdown("🔸 **Estática de la Serie B (Antes de / Después de):**")
            st.write(mct.get("enfoque_serie_b", ""))
            
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("##### ⚖️ Resolución de la Paradoja:")
        st.warning(mct.get("respuesta_a_la_paradoja", ""))

    # PESTAÑA 2: RAMIFICACIONES MECÁNICAS Y EXISTENCIALES
    with tab_ramificaciones:
        st.markdown("#### Impacto en el Tejido de la Realidad y la Acción Humana")
        rami = data.get("ramificaciones_mecanicas_y_existenciales", {})
        
        st.markdown("⛓️ **Estructura Causal del Cosmos:**")
        st.write(rami.get("causalidad", ""))
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("🗽 **Viabilidad del Libre Albedrío:**")
        st.info(rami.get("libre_albedrio", ""))

    # PESTAÑA 3: INFORME DE TENSIONES FILOSÓFICAS
    with tab_tensiones:
        st.markdown("#### Fricciones Epistémicas e Inconsistencias")
        st.write("Vulnerabilidades lógicas que la tesis arrastra de forma inevitable:")
        
        tensiones = data.get("informe_tensiones_filosoficas", [])
        if tensiones:
            for ten in tensiones:
                grav = ten.get("gravedad_teorica", "Leve")
                if "Crítica" in grav:
                    st.error(f"🚨 **[Fricción CRÍTICA]** {ten.get('nucleo_de_la_tension', '')}")
                elif "Moderada" in grav:
                    st.warning(f"⚠️ **[Fricción MODERADA]** {ten.get('nucleo_de_la_tension', '')}")
                else:
                    st.info(f"💡 **[Fricción LEVE]** {ten.get('nucleo_de_la_tension', '')}")
        else:
            st.success("✨ No se han aislado inconsistencias estructurales obvias en la tesis planteada.")

    # PESTAÑA 4: JSON EXPORTABLE
    with tab_json:
        st.json(data)
        st.download_button(
            label="📥 Descargar Auditoría Temporal (JSON)",
            data=json.dumps(data, indent=2, ensure_ascii=False),
            file_name="auditoria_cronometafisica.json",
            mime="application/json"
        )
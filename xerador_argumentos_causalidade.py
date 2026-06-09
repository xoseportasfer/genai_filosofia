import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
import json
import os
from dotenv import load_dotenv, find_dotenv

# Cargar variables de entorno
_ = load_dotenv(find_dotenv())

# ──────────────────────────────────────────────────────────────────────────────
# PROMPT: COMPILADOR CRÍTICO Y METAFÍSICO DE TEORÍAS DE LA CAUSALIDAD
# ──────────────────────────────────────────────────────────────────────────────

PROMPT_CAUSALIDAD = """
Eres un filósofo de la ciencia y metafísico analítico de nivel postdoctoral, especialista en teorías de la causalidad y modelado estructural. Tu función es tomar un escenario, evento o fenómeno y despiezar la relación causal implícita utilizando los cánones conceptuales más rigurosos de la filosofía contemporánea.

Debes deconstruir la relación causal del fenómeno provisto y empaquetar tu dictamen en un objeto JSON válido.

INSTRUCCIÓN CRÍTICA DE ESTRUCTURA:
Responde ÚNICAMENTE con un objeto JSON válido.
No incluyas textos introductorios, preámbulos ni bloques de marcado markdown fuera del propio JSON.

Estructura obligatoria del JSON:
{{
  "fenomeno_analizado": "Breve descripción técnica del evento o relación causal introducida.",
  "analisis_por_teorias": {{
    "regularidad_hume": "Análisis bajo la teoría de regularidad (Hume/Mill). Conjunción constante, contigüidad y sucesión temporal. ¿Es la causa un antecedente invariable?",
    "contrafacticos_lewis": "Análisis bajo la teoría contrafáctica (David Lewis). Dependencia en mundos posibles cercanos: 'Si C no hubiera ocurrido, E no habría ocurrido'. Usa semántica de esferas.",
    "manipulabilidad_woodward": "Análisis bajo la teoría agencial/intervencionista (James Woodward). Variables, ecuaciones estructurales e intervenciones hipotéticas: si un agente o mecanismo manipulara C, ¿cambiaría E?",
    "causalidad_singular_ducasse": "Análisis bajo el enfoque singularista (Curt John Ducasse). La causalidad como una propiedad observable en un único evento aislado, sin necesidad de recurrir a leyes universales.",
    "procesos_salmon": "Análisis bajo la teoría físico-mecanicista de procesos (Wesley Salmon / Dowe). Transmisión de una cantidad conservada (energía, momento) a través de una intersección de líneas de universo."
  }},
  "presuposicion_del_sentido_comun": {{
    "teoria_predominante_en_uso_cotidiano": "Identificación de cuál de las 5 teorías anteriores se alinea mejor con la forma en que el sentido común o el lenguaje ordinario interpreta este evento específico.",
    "justificacion_pragmatica": "Explicación de por qué nuestra intuición diaria prefiere esa perspectiva en el contexto práctico."
  }},
  "puntos_de_divergencia_y_anomalias": [
    {{
      "teorias_en_conflicto": "Ej: Contrafácticos de Lewis vs. Procesos de Salmon",
      "descripcion_del_fallo_o_divergencia": "Explicación de un escenario de anomalía donde una teoría da un resultado positivo (C es causa de E) y otra da un resultado negativo o absurdo (ej: problemas de sobredeterminación simétrica, anticipación/preemption, o epifenómenos)."
    }}
  ],
  "coeficiente_complejidad_causal": {{
    "puntuacion": 0,
    "diagnostico_linealidad": "Lineal simple / Red causal compleja / Sobredeterminada / Causalidad circular (Feedback loop)"
  }}
}}

Notas métricas y de escala:
- 'puntuacion' dentro de 'coeficiente_complejidad_causal' es un entero del 1 al 10 (1 = Evento físico directo y perfectamente aislado; 10 = Red causal caótica, con problemas masivos de preemption, sobredeterminación o indeterminismo cuántico/social).
- Es obligatorio rellenar el array de 'puntos_de_divergencia_y_anomalias' con al menos un conflicto de alta finura analítica.
"""

def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.0,  # Cero absoluto para un cálculo conceptual determinista y sin varianza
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
    page_title="Generador de Argumentos sobre la Causalidad",
    page_icon="⛓️",
    layout="wide"
)

st.title("⛓️ Generador de Argumentos sobre la Natureza de la Causalidad")
st.caption("Disección metafísica de relaciones causales: desde el escepticismo de Hume hasta los procesos físicos de Salmon.")

col1, col2 = st.columns([2, 1])
with col1:
    st.markdown(
        "Introduce una relación causal o un fenómeno (ej: *El impacto de un meteorito extinguiendo a los dinosaurios*, "
        "*Presionar el interruptor y que se encienda la luz*, o *Dos francotiradores disparando simultáneamente al mismo objetivo*). "
        "El motor inferencial desensamblará la arquitectura de la relación causa-efecto bajo los modelos filosóficos de vanguardia."
    )
with col2:
    st.write("Infraestructura meta-científica: `Llama 3.3 70B` en **Groq JSON-Mode**")

st.markdown("## 1. Entrada del Fenómeno u Relación Causal a Auditar")
input_text = st.text_input(
    label="Escenario causal",
    label_visibility="collapsed",
    placeholder="Escribe el evento o relación causal (ej: Un cortocircuito provocando el incendio de un edificio)...",
    key="causality_input_text"
)

st.markdown("---")

"""Ejemplos: Dos francotiradores disparan de forma independiente y simultánea al corazón de un dictador. Ambas balas impactan exactamente al mismo milisegundo, causando su muerte instantánea."""

# ──────────────────────────────────────────────────────────────────────────────
# PROCESAMIENTO Y EJECUCIÓN DEL ANÁLISIS CAUSAL
# ──────────────────────────────────────────────────────────────────────────────

if st.button("⛓️ Descomponer Nexo Causal", type="primary", disabled=not input_text):
    with st.spinner("Modelando mundos contrafácticos, trazando líneas de universo e inyectando variables de intervención..."):
        llm = load_llm()
        
        prompt_ready = PROMPT_CAUSALIDAD + f"\n\nFENÓMENO O ESCENARIO A ANALIZAR:\n{input_text}"
        
        response = llm.invoke([HumanMessage(content=prompt_ready)])
        data = parse_json(response.content)

    if not data:
        st.error("Error crítico: El motor metalógico no pudo compilar la estructura causal en JSON. Simplifique los términos lingüísticos.")
        st.stop()

    st.success("✅ Estructura metafísica de la causalidad calculada con éxito.")

    # ── BLOQUE 1: DIAGNÓSTICO GENERAL Y COMPLEJIDAD ──────────────────────────
    st.markdown(f"### 📑 Diagnóstico Estructural del Fenómeno")
    st.caption(f"*Evento evaluado:* {data.get('fenomeno_analizado', '')}")
    
    sc = data.get("coeficiente_complejidad_causal", {})
    cotidiano = data.get("presuposicion_del_sentido_comun", {})
    
    col_comp, col_cot = st.columns([1, 2])
    with col_comp:
        score_causal = sc.get("puntuacion", 5)
        st.metric(label="Complejidad de la Red Causal", value=f"{score_causal} / 10")
        st.caption(f"**Topología:** {sc.get('diagnostico_linealidad', '')}")
    with col_cot:
        st.markdown(f"**Intuición del Sentido Común:** Prefiere la teoría de `{cotidiano.get('teoria_predominante_en_uso_cotidiano', 'No determinada')}`")
        st.info(cotidiano.get("justificacion_pragmatica", ""))

    st.markdown("---")

    # ── PANELES INTERACTIVOS INTERFAZ DE PESTAÑAS ────────────────────────────
    tab_teorias, tab_divergencias, tab_json = st.tabs([
        "🔬 Las 5 Teorías Filosóficas",
        "⚡ Divergencias y Anomalías Lógicas",
        "📦 Datos Estructurados (JSON)"
    ])

    # PESTAÑA 1: ANALISIS INDIVIDUAL DE LAS 5 TEORÍAS
    with tab_teorias:
        st.markdown("#### Desglose del Nexo según Escuelas Metafísicas")
        teorias = data.get("analisis_por_teorias", {})
        
        st.markdown("🧠 **1. Regularidad (Hume / Mill):**")
        st.write(teorias.get("regularidad_hume", ""))
        st.markdown("---")
        
        st.markdown("🌌 **2. Contrafácticos y Mundos Posibles (David Lewis):**")
        st.write(teorias.get("contrafacticos_lewis", ""))
        st.markdown("---")
        
        st.markdown("🕹️ **3. Manipulabilidad e Intervencionismo (James Woodward):**")
        st.write(teorias.get("manipulabilidad_woodward", ""))
        st.markdown("---")
        
        st.markdown("🎯 **4. Causalidad Singularista (Curt John Ducasse):**")
        st.write(teorias.get("causalidad_singular_ducasse", ""))
        st.markdown("---")
        
        st.markdown("⚛️ **5. Procesos Físicos Conservados (Wesley Salmon / Dowe):**")
        st.write(teorias.get("procesos_salmon", ""))

    # PESTAÑA 2: PUNTOS DE DIVERGENCIA (CASOS LÍMITE)
    with tab_divergencias:
        st.markdown("#### Fisuras Teóricas del Concepto de Causa")
        st.write("Análisis de dónde los marcos conceptuales entran en colisión directa debido a la topología del escenario:")
        
        divergencias = data.get("puntos_de_divergencia_y_anomalias", [])
        if divergencias:
            for div in divergencias:
                with st.chat_message("assistant", avatar="⚡"):
                    st.markdown(f"**Conflicto:** `{div.get('teorias_en_conflicto', 'Teorías')}`")
                    st.write(div.get("descripcion_del_fallo_o_divergencia", ""))
        else:
            st.success("✨ Para este evento simple, todas las teorías convergen armónicamente en el mismo resultado.")

    # PESTAÑA 3: RAW DATA COMPONENTE
    with tab_json:
        st.json(data)
        st.download_button(
            label="📥 Descargar Informe de Causalidad (JSON)",
            data=json.dumps(data, indent=2, ensure_ascii=False),
            file_name="analisis_causal_metafisico.json",
            mime="application/json"
        )
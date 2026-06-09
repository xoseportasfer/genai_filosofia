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
# PROMPT: FILOSOFÍA DE LA TECNOLOGÍA Y ÉTICA DE SISTEMAS AUTÓNOMOS
# ──────────────────────────────────────────────────────────────────────────────

PROMPT_FILOSOFIA_IA = """
Eres un filósofo de la tecnología especialista en Ética de la Inteligencia Artificial, Filosofía de la Ciencia y Sistemas Autónomos Complejos. Tu área de peritaje es evaluar dilemas sociotécnicos de vanguardia, analizando cómo la automatización altera los conceptos de agencia, responsabilidad moral y opacidad epistémica.

Tu tarea es ejecutar una auditoría filosófica profunda del dilema ético-tecnológico provisto.

INSTRUCCIÓN CRÍTICA DE ESTRUCTURA:
Responde ÚNICAMENTE con un objeto JSON válido.
No incluyas texto explicativo, preámbulos ni bloques de markdown fuera del JSON.

Estructura obligatoria del JSON:
{{
  "mapeo_conceptual_tecnologico": {{
    "area_problematica": "Vehículos Autónomos / Sesgos Algorítmicos / Privacidad y Vigilancia Masiva / Derechos de la IA / Responsabilidad Moral Automatizada",
    "vectores_tecnofilosoficos": "Un párrafo de 2-3 frases que sintetice cómo el dilema altera la relación entre el ser humano y el artefacto técnico (ej: Mediación tecnológica, Instrumentalismo crítico, Posthumanismo)."
  }},
  
  "marcos_conceptuales_aplicables": [
    {{
      "teoria_filosofica": "Ej: Ética de la Información de Floridi, Tecnoética Crítica de Feenberg, Teoría del Actor-Red (Latour), Determinismo Tecnológico",
      "aplicacion_al_caso": "Explicación de cómo este marco conceptual de la filosofía de la tecnología arroja luz sobre el problema específico."
    }}
  ],
  
  "limites_de_las_teorias_clasicas": [
    {{
      "teoria_clasica": "Utilitarismo / Deontología Kantiana / Ética de la Virtud",
      "punto_de_colapso": "Explicación formal de por qué esta teoría tradicional muestra insuficiencias ante la IA (ej: El utilitarismo colapsa ante la falta de predictibilidad de cajas negras, Kant falla al no poder otorgar estatus de agente moral al código autónomo)."
    }}
  ],
  
  "nuevas_patologias_epistemicas": {{
    "descripcion_patologia": "Ej: Brecha de responsabilidad (Responsibility Gap), Opacidad Algorítmica (Black Box Problem), Desajuste de Valores (Value Alignment Problem).",
    "analisis_impacto": "Deconstrucción analítica de cómo esta patología imposibilita o complica la atribución de culpabilidad moral, penal o civil al sistema sociotécnico."
  }},
  
  "informe_solidez": {{
    "indice_vanguardia_etica": 0,
    "directriz_de_diseno_filosofico": "Una propuesta axiológica concreta para ingenieros y legisladores sobre cómo programar, limitar o regular este sistema autónomo preservando la agencia moral humana."
  }}
}}

Notas métricas y de escala:
- 'indice_vanguardia_etica' es un entero de 0 a 10 (0 = Problema de automatización simple resuelto por códigos regulatorios vigentes; 10 = Una anomalía ética de frontera que exige reformular los conceptos mismos de 'humano', 'agente' y 'derecho').
- Es obligatorio rellenar todos los arrays con un análisis exhaustivo enfocado en el caso de entrada.
"""

"""Exemplo: Un sistema de inteligencia artificial basado en redes de aprendizaje profundo y lógica de caja negra es desplegado por un tribunal judicial para determinar de forma autónoma la libertad condicional de los reclusos. Tras un año de uso, se demuestra que la red neuronal aplica un sesgo sistémico opaco que duplica de forma injustificada el tiempo en prisión de personas de ciertas minorías, basándose en correlaciones ocultas de código postal y patrones de lenguaje de su historial. Dado que el algoritmo fue entrenado mediante procesos evolutivos estocásticos, ni los programadores originales, ni los jueces, ni la empresa auditora pueden descifrar o auditar exactamente el vector matemático o la premisa intermedia que toma la red para denegar las libertades, diluyendo por completo la responsabilidad de la sentencia y dejando a los afectados sin una vía de apelación racional."""

def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile", 
        temperature=0.0,  # Rigor conceptual y repetibilidad taxonómica en cero absoluto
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
    page_title="Analizador de Dilemas de IA",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Analizador Filosófico de Dilemas Tecnológicos y de IA")
st.caption("Escrutinio de la mediación técnica, brechas de responsabilidad y límites de la ética clásica ante sistemas autónomos.")

col1, col2 = st.columns([2, 1])
with col1:
    st.markdown(
        "Ingresa un dilema ético relacionado con el despliegue de sistemas artificiales avanzados (ej: sesgos opacos de contratación, "
        "atribución de culpa en accidentes de conducción autónoma, o el uso de LLMs en decisiones de defensa militar). "
        "El sistema desnudará sus **patologías epistémicas** y evaluará los límites del pensamiento tradicional."
    )
with col2:
    st.write("Motor filosófico: `Llama 3.3 70B` en **Groq JSON-Mode**")

st.markdown("## 1. Entrada del Escenario o Dilema de la IA")
input_text = st.text_area(
    label="Dilema de la Inteligencia Artificial",
    label_visibility="collapsed",
    placeholder="Escribe o pega aquí el escenario sociotécnico o algorítmico que deseas someter a prueba...",
    height=150,
    key="ai_ethics_input_text"
)

st.markdown("---")

# ──────────────────────────────────────────────────────────────────────────────
# EJECUCIÓN DE LA AUDITORÍA TECNOFILOSÓFICA
# ──────────────────────────────────────────────────────────────────────────────

if st.button("🤖 Auditar Sistema Autónomo", type="primary", disabled=not input_text):
    with st.spinner("Decodificando cajas negras, midiendo la brecha de control y evaluando colapsos éticos..."):
        llm = load_llm()
        
        prompt_ready = PROMPT_FILOSOFIA_IA + f"\n\nDILEMA DE IA A ANALIZAR:\n{input_text}"
        
        response = llm.invoke([HumanMessage(content=prompt_ready)])
        data = parse_json(response.content)

    if not data:
        st.error("No se pudo estructurar el dictamen tecnofilosófico. El formato de salida de la API experimentó una anomalía.")
        st.stop()

    st.success("✅ Auditoría del dilema sociotécnico finalizada.")

    # ── RESUMEN GENERAL DE CLASIFICACIÓN Y MÉTRICAS ───────────────────────────
    st.markdown("### 📊 Cartografía de Mediación Tecnológica")
    mapeo = data.get("mapeo_conceptual_tecnologico", {})
    informe = data.get("informe_solidez", {})
    
    col_area, col_score = st.columns([2, 1])
    with col_area:
        st.subheader(f"📌 Vector de Impacto: `{mapeo.get('area_problematica', 'No determinado')}`")
        st.info(mapeo.get("vectores_tecnofilosoficos", ""))
    with col_score:
        score = informe.get("indice_vanguardia_etica", 5)
        st.metric(label="Índice de Frontera / Vanguardia Ética", value=f"{score} / 10")

    st.markdown("---")

    # ── PANELES INTERACTIVOS INTERFAZ DE PESTAÑAS ────────────────────────────
    tab_marcos, tab_limites, tab_patologias, tab_json = st.tabs([
        "🔬 Filosofía de la Tecnología (Marcos)",
        "🚨 Colapso de Teorías Clásicas",
        "⚠️ Patologías Epistémicas Modernas",
        "📦 Datos Crudos (JSON)"
    ])

    # PESTAÑA 1: MARCOS DE FILOSOFÍA DE LA TECNOLOGÍA CONTEMPORÁNEA
    with tab_marcos:
        st.markdown("#### Lentes Epistémicos de la Técnica")
        marcos = data.get("marcos_conceptuales_aplicables", [])
        
        if marcos:
            for m in marcos:
                with st.chat_message("assistant", avatar="📚"):
                    st.markdown(f"**Teoría:** `{m.get('teoria_filosofica', 'Marco')}`")
                    st.write(m.get("aplicacion_al_caso", ""))
        else:
            st.info("No se generaron marcos tecnofilosóficos de referencia.")

    # PESTAÑA 2: LÍMITES DE LAS TEORÍAS ÉTICAS TRADICIONALES
    with tab_limites:
        st.markdown("#### ¿Por qué fallan las herramientas éticas del pasado?")
        limites = data.get("limites_de_las_teorias_clasicas", [])
        
        if limites:
            for l in limites:
                with st.chat_message("user", avatar="🛑"):
                    st.markdown(f"**Teoría Clásica Insuficiente:** `{l.get('teoria_clasica', 'Teoría')}`")
                    st.error(l.get("punto_de_colapso", ""))
        else:
            st.success("🎉 Las teorías éticas tradicionales logran asimilar el dilema sin quiebres evidentes.")

    # PESTAÑA 3: PATOLOGÍAS EPISTÉMICAS DE LA INTELIGENCIA ARTIFICIAL
    with tab_patologias:
        st.markdown("#### Fenómenos de Frontera y Atribución de Responsabilidad")
        patologias = data.get("nuevas_patologias_epistemicas", {})
        
        st.warning(f"**Patología Identificada:** {patologias.get('descripcion_patologia', 'No especificada.')}")
        st.markdown(f"<div style='background-color:#fff2e6; padding:15px; border-radius:5px; color:#804000; border-left:5px solid #ff8000; font-size:1.05em;'>"
                    f"{patologias.get('analisis_impacto', '')}"
                    f"</div>", unsafe_allow_html=True)
        
        st.markdown("<br>##### 🛠️ Directriz de Diseño Axiológico Sugerida:")
        st.success(informe.get("directriz_de_diseno_filosofico", "No generada."))

    # PESTAÑA 4: COMPONENTE JSON RAW
    with tab_json:
        st.json(data)
        st.download_button(
            label="📥 Descargar Auditoría Tecnofilosófica (JSON)",
            data=json.dumps(data, indent=2, ensure_ascii=False),
            file_name="auditoria_filosofica_ia.json",
            mime="application/json"
        )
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
# PROMPT: COHERENTISMO NORMATIVO Y ESCALADA DE CONTRADICCIONES ÉTICAS
# ──────────────────────────────────────────────────────────────────────────────

PROMPT_DETECTOR_INCONSISTENCIAS = """
Eres un filósofo analítico experto en Metaética, Lógica Deóntica y Epistemología Moral. Tu especialidad es auditar sistemas de creencias morales, códigos normativos y matrices de opinión para identificar brechas de consistencia interna, dobles estándares y fallos de universalización bajo los estándares rigurosos del coherentismo ético.

Tu tarea es deconstruir el texto o conjunto de creencias morales suministrado para exponer sus contradicciones lógicas.

INSTRUCCIÓN CRÍTICA DE ESTRUCTURA:
Responde ÚNICAMENTE con un objeto JSON válido.
No incluyas explicaciones externas, preámbulos ni bloques de markdown fuera del JSON.

Estructura obligatoria del JSON:
{{
  "diagnostico_sistema_moral": "Un párrafo de 3-4 frases que defina la arquitectura general del sistema moral analizado (ej: Deontología fragmentada, Consecuencialismo intuitivo sesgado, Dogmatismo dogmático) y exponga su grado general de consistencia epistémica.",
  
  "inconsistencias_detectadas": [
    {{
      "tipologia_fallo": "Contradicción Lógica Directa / Doble Estándar (Asimetría de Actor) / Excepción Ad Hoc No Justificada / Principios en Anulación Mutua",
      "principios_en_colision": "Los dos o más preceptos o valores que entran en conflicto directo dentro del sistema.",
      "analisis_de_coherencia": "Explicación técnica de por qué estas creencias no pueden sostenerse simultáneamente de forma lógica. Detalla si el autor incurre en un sesgo de endogrupo/exogrupo o viola el principio de universalización.",
      "propuesta_de_resolucion": "La reestructuración conceptual exacta requerida para salvar la consistencia (ej: subordinar un principio a otro mediante jerarquía deóntica, eliminar la excepción arbitraria, redefinir el alcance del valor)."
    }}
  ],
  
  "auditoria_universalizacion": {{
    "test_imperativo_categorico": "Evaluación de si el sistema moral colapsaría si todas las personas o instituciones adoptaran sus mismas excepciones y dobles estándares.",
    "asimetria_identitaria": "Análisis de si el sistema aplica un rasgo de indulgencia moral arbitrario basado en quién ejecuta la acción en lugar de qué acción se ejecuta."
  }},
  
  "metricas_coherencia": {{
    "puntuacion_consistencia_interna": 0,
    "entropia_moral": "Baja / Media / Alta"
  }}
}}

Notas métricas y de escala:
- 'puntuacion_consistencia_interna' es un entero de 0 a 10 (0 = Sistema caótico, totalmente autocontradictorio y basado en dobles estándares flagrantes; 10 = Sistema axiomático ético perfectamente consistente y universalizable).
- Si el texto suministrado no muestra inconsistencias evidentes, debes forzar al modelo a buscar tensiones latentes o sutilezas conceptuales en la jerarquía de valores, pero nunca dejes vacía la lista de 'inconsistencias_detectadas'.
"""

"""Exemplo:Sostengo que la vida humana es absolutamente sagrada, inviolable y un derecho supremo que ningún gobierno ni individuo puede arrebatar bajo ninguna circunstancia, por lo que estoy radicalmente en contra del aborto y la eutanasia. Sin embargo, apoyo con total firmeza la pena de muerte para criminales peligrosos porque han perdido su derecho a vivir, y considero que nuestro gobierno está justificado a bombardear de forma preventiva ciudades extranjeras si eso protege la seguridad nacional de nuestros ciudadanos, ya que las vidas de nuestra gente lógicamente valen más que las de los de fuera."""

def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile", 
        temperature=0.0,  # Cero absoluto para garantizar un escrutinio axiomático rígido y determinista
        model_kwargs={"response_format": {"type": "json_object"}}  # Enforzamiento estricto JSON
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
    page_title="Detector de Inconsistencias Morales",
    page_icon="⚖️",
    layout="wide"
)

st.title("⚖️ Detector de Inconsistencias en Sistemas Morales")
st.caption("Escrutinio analítico de lógica deóntica, deconstrucción de dobles estándares y test de universalización.")

col1, col2 = st.columns([2, 1])
with col1:
    st.markdown(
        "Ingresa el conjunto de creencias morales, dogmas ideológicos, códigos de conducta o un manifiesto normativo. "
        "El motor lógico desnudará la **infraestructura conceptual**, aislando las contradicciones flagrantes, "
        "las excepciones *ad hoc* y las asimetrías de actor, proponiendo soluciones de reestructuración."
    )
with col2:
    st.write("Motor computacional: `Llama 3.3 70B` vía **Groq JSON-Mode**")

st.markdown("## 1. Sistema Normativo o Conjunto de Creencias a Auditar")
input_text = st.text_area(
    label="Creencias morales a evaluar",
    label_visibility="collapsed",
    placeholder="Escribe o pega aquí los principios morales o la declaración de intenciones que deseas escanear...",
    height=160,
    key="moral_inconsistency_input"
)

st.markdown("---")

# ──────────────────────────────────────────────────────────────────────────────
# EJECUCIÓN DE LA AUDITORÍA DEÓNTICA
# ──────────────────────────────────────────────────────────────────────────────

if st.button("⚖️ Escanear Coherencia Deóntica", type="primary", disabled=not input_text):
    with st.spinner("Ejecutando test de universalización y aislando asimetrías éticas..."):
        llm = load_llm()
        
        prompt_ready = PROMPT_DETECTOR_INCONSISTENCIAS + f"\n\nSISTEMA MORAL A ANALIZAR:\n{input_text}"
        
        response = llm.invoke([HumanMessage(content=prompt_ready)])
        data = parse_json(response.content)

    if not data:
        st.error("Error en el escaneo deóntico. El sistema no logró mapear la consistencia estructural del texto.")
        st.stop()

    st.success("✅ Auditoría de consistencia moral finalizada.")

    # ── RESUMEN GENERAL DEL DIAGNÓSTICO ───────────────────────────────────────
    st.markdown("### 📊 Diagnóstico del Sistema Normativo")
    st.info(data.get("diagnostico_sistema_moral", "Análisis general no disponible."))
    
    metricas = data.get("metricas_coherencia", {})
    col_score, col_entropy = st.columns(2)
    with col_score:
        score = metricas.get("puntuacion_consistencia_interna", 5)
        st.metric(label="Índice de Consistencia Interna", value=f"{score} / 10")
    with col_entropy:
        st.metric(label="Entropía o Inestabilidad Moral", value=metricas.get("entropia_moral", "Media"))

    st.markdown("---")

    # ── PANELES INTERACTIVOS INTERFAZ DE PESTAÑAS ────────────────────────────
    tab_fallos, tab_universal, tab_json = st.tabs([
        "🚨 Inconsistencias e Implosiones Lógicas",
        "🔬 Test de Universalización (Filtro Kantiano)",
        "📦 Datos Estructurados (JSON)"
    ])

    # PESTAÑA 1: INCONSISTENCIAS DETECTADAS
    with tab_fallos:
        st.markdown("#### Quiebras Conceptuales e Implosiones Normativas")
        inconsistencias = data.get("inconsistencies_detectadas", data.get("inconsistencias_detectadas", []))
        
        if inconsistencias:
            for inc in inconsistencias:
                tipo = inc.get("tipologia_fallo", "Contradicción")
                
                if "Directa" in tipo or "Anulación" in tipo:
                    badge = "🔴 QUIEBRA DIRECTA"
                else:
                    badge = "🟡 ASIMETRÍA / SESGO"
                    
                with st.expander(f"⚠️ {inc.get('principios_en_colision', 'Conflicto')} — {badge}"):
                    st.markdown(f"**Tipología del Fallo:** `{tipo}`")
                    st.error(f"**Análisis de Incoherencia:**\n{inc.get('analisis_de_coherencia', '')}")
                    st.success(f"**Vía de Resolución Sugerida:**\n{inc.get('propuesta_de_resolucion', '')}")
        else:
            st.info("No se hallaron quiebras normativas evidentes en la superficie textual.")

    # PESTAÑA 2: AUDITORÍA DE UNIVERSALIZACIÓN
    with tab_universal:
        st.markdown("#### Examen del Imperativo Categórico y Asimetrías")
        audit_u = data.get("auditoria_universalizacion", {})
        
        with st.chat_message("user", avatar="📐"):
            st.markdown("**Test de Colapso por Universalización:**")
            st.write(audit_u.get("test_imperativo_categorico", ""))
            
        with st.chat_message("assistant", avatar="🎭"):
            st.markdown("**Asimetría Identitaria o Excepciones de Actor:**")
            st.warning(audit_u.get("asimetria_identitaria", ""))

    # PESTAÑA 3: JSON RAW
    with tab_json:
        st.json(data)
        st.download_button(
            label="📥 Descargar Informe de Coherencia Moral (JSON)",
            data=json.dumps(data, indent=2, ensure_ascii=False),
            file_name="auditoria_inconsistencias_morales.json",
            mime="application/json"
        )
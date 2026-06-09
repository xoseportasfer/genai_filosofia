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
# PROMPT: AUDITORÍA DE LÓGICA FILOSÓFICA Y DECONSTRUCCIÓN ARGUMENTATIVA
# ──────────────────────────────────────────────────────────────────────────────

PROMPT_FALACIAS = """
Eres un profesor de lógica formal e informal y un analista del discurso filosófico experto en el método analítico. Tu especialidad es desmantelar argumentos en lenguaje natural, aislar falacias y evaluar la validez epistémica de las conclusiones.

Tu tarea es ejecutar un escrutinio lógico absoluto del texto provisto.

INSTRUCCIÓN CRÍTICA DE ESTRUCTURA:
Responde ÚNICAMENTE con un objeto JSON válido.
No incluyas texto explicativo, introducciones ni bloques de markdown fuera del JSON.

Estructura obligatoria del JSON:
{{
  "evaluacion_epistemica": "Un párrafo de 3-4 frases que resuma la calidad del argumento, determinando si la conclusión está viciada en su raíz o si se trata de un defecto de presentación retórica.",
  
  "silogismo_origen": {{
    "premisas": ["Lista de premisas implícitas o explícitas detectadas"],
    "conclusion": "La conclusión real que el autor pretende demostrar"
  }},
  
  "falacias_detectadas": [
    {{
      "tipo_falacia": "Formal (Afirmación del consecuente, etc.) / Informal (Ad Hominem, Hombre de paja, Falsa equivalencia, Petitio Principii, etc.)",
      "nombre_falacia": "Nombre específico de la falacia",
      "evidencia_literal": "Fragmento exacto extraído del texto",
      "refutacion_logica": "Explicación técnica de por qué este paso lógico viola las reglas de la inferencia.",
      "alcance_daño": "Invalida todo el argumento / Invalida solo una premisa secundaria"
    }}
  ],
  
  "recursos_retoricos_legitimos": [
    {{
      "recurso": "Ej: Analogía heurística, Énfasis patético legítimo, Argumento de autoridad justificado",
      "evidencia_literal": "Texto literal",
      "justificacion_filosofica": "Por qué este recurso no constituye una falacia en este contexto específico."
    }}
  ],
  
  "reconstruccion_valida": {{
    "texto_depurado": "El argumento reescrito de forma limpia, rigurosa y libre de falacias u ornamentos engañosos.",
    "conclusion_se_sostiene": "Sí / No / Parcialmente",
    "analisis_post_depuracion": "Explicación de si la conclusión se puede derivar legítimamente una vez eliminados los vicios argumentativos."
  }}
}}
"""

def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile", 
        temperature=0.0,  # Temperatura cero para asegurar el máximo rigor analítico-lógico
        model_kwargs={"response_format": {"type": "json_object"}}  # Fuerza la salida JSON nativa a nivel API
    )

def parse_json(raw: str) -> dict:
    try:
        text = raw.strip().replace("```json", "").replace("```", "")
        return json.loads(text)
    except Exception:
        # Intento de rescate por recorte en caso de caracteres extraños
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
    page_title="Detector de Falacias Filosóficas",
    page_icon="⚖️",
    layout="wide"
)

st.title("⚖️ Detector de Falacias en Argumentos Filosóficos")
st.caption("Deconstrucción lógica, separación retórica-falacia y reconstrucción argumentativa limpia.")

col1, col2 = st.columns([2, 1])
with col1:
    st.markdown(
        "Introduce un argumento filosófico, columna de opinión o texto persuasivo en lenguaje natural. "
        "El motor lógico extraerá el silogismo subyacente, identificará **falacias formales e informales**, "
        "salvaguardará la retórica legítima y reescribirá el argumento para verificar si su conclusión se sostiene."
    )
with col2:
    st.write("Motor analítico: `Llama 3.3 70B` con **JSON Mode**")

st.markdown("## 1. Entrada del Argumento")
input_text = st.text_area(
    label="Argumento a evaluar",
    label_visibility="collapsed",
    placeholder="Pega aquí el texto filosófico o el argumento que deseas auditar...",
    height=200,
    key="fallacy_input_text"
)

st.markdown("---")

# ──────────────────────────────────────────────────────────────────────────────
# PROCESAMIENTO ANALÍTICO Y RENDERIZADO VISUAL
# ──────────────────────────────────────────────────────────────────────────────

if st.button("⚖️ Auditar Estructura Lógica", type="primary", disabled=not input_text):
    with st.spinner("Desacoplando premisas y analizando validez de las inferencias..."):
        llm = load_llm()
        
        prompt_ready = PROMPT_FALACIAS + f"\n\nTEXTO A ANALIZAR:\n{input_text}"
        
        response = llm.invoke([HumanMessage(content=prompt_ready)])
        data = parse_json(response.content)

    if not data:
        st.error("No se ha podido procesar el argumento. El motor no devolvió la estructura analítica esperada.")
        st.stop()

    st.success("✅ Auditoría lógica completada con éxito.")

    # ── BLOQUE 1: DIAGNÓSTICO EPISTÉMICO Y SILOGISMO ORIGINAL ─────────────────
    st.markdown("### 📊 Veredicto Epistémico General")
    st.info(data.get("evaluacion_epistemica", "Análisis no disponible."))
    
    col_pre, col_con = st.columns(2)
    silogismo = data.get("silogismo_origen", {})
    with col_pre:
        st.markdown("**Premisas Identificadas (Mapa Base):**")
        premisas = silogismo.get("premisas", [])
        for p in premisas:
            st.markdown(f"• _{p}_")
    with col_con:
        st.markdown("**Conclusión Pretendida:**")
        st.warning(f"🎯 {silogismo.get('conclusion', 'No especificada')}")

    st.markdown("---")

    # ── PANELES INTERACTIVOS DE DESGLOSE DE FALLOS Y RETÓRICA ─────────────────
    tab_falacias, tab_retorica, tab_depuracion, tab_json = st.tabs([
        "🚨 Falacias Detectadas",
        "💎 Retórica Legítima",
        "🛠️ Reconstrucción y Filtro",
        "📦 JSON Estructurado"
    ])

    # PESTAÑA 1: MATRIZ DE FALACIAS
    with tab_falacias:
        st.markdown("#### Desglose de Infracciones Lógicas")
        falacias = data.get("falacias_detectadas", [])
        
        if falacias:
            for item in falacias:
                # Determinar color de alerta según el daño
                es_critico = "Invalida todo" in item.get("alcance_daño", "")
                tipo_alert = "🔴 CRÍTICO" if es_critico else "🟡 PARCIAL"
                
                with st.expander(f"📍 [{tipo_alert}] {item.get('nombre_falacia', 'Falacia')} ({item.get('tipo_falacia', '')})"):
                    st.markdown(f"**Evidencia textual:** _\"{item.get('evidencia_literal', '')}\"_\n")
                    st.error(f"**Refutación técnica:** {item.get('refutacion_logica', '')}")
                    st.caption(f"**Impacto estructural:** {item.get('alcance_daño', '')}")
        else:
            st.success("🎉 ¡Excelente! No se han detectado falacias lógicas formales ni informales en este argumento.")

    # PESTAÑA 2: RECURSOS RETÓRICOS VÁLIDOS
    with tab_retorica:
        st.markdown("#### Recursos Estilísticos Legítimos")
        st.write("Frecuentemente se confunden las figuras persuasivas con falacias. Esta sección aísla los recursos válidos:")
        
        retorica = data.get("recursos_retoricos_legitimos", [])
        if retorica:
            for rec in retorica:
                with st.chat_message("assistant", avatar="💎"):
                    st.markdown(f"**Recurso:** `{rec.get('recurso', 'Persuasión')}`")
                    st.markdown(f"**Pasaje:** _\"{rec.get('evidencia_literal', '')}\"_")
                    st.info(f"**Justificación filosófica:** {rec.get('justificacion_filosofica', '')}")
        else:
            st.info("El texto carece de ornamentos retóricos significativos; es puramente expositivo o lineal.")

# PESTAÑA 3: RECONSTRUCCIÓN DEL ARGUMENTO
    with tab_depuracion:
        st.markdown("#### Reconstrucción del Argumento (Filtro Anti-Falacias)")
        reconstruccion = data.get("reconstruccion_valida", {})
        
        # CORREGIDO: Cambiado 'reconstruction' por 'reconstruccion'
        sostiene = reconstruccion.get("conclusion_se_sostiene") or "No"
        
        if sostiene.strip().lower() in ["sí", "si", "yes"]:
            st.subheader("Estatus del argumento depurado: 🟢 LA CONCLUSIÓN SE SOTIENE")
        elif sostiene.strip().lower() in ["parcialmente", "partially"]:
            st.subheader("Estatus del argumento depurado: 🟡 VALIDEZ CONDICIONAL O PARCIAL")
        else:
            st.subheader("Estatus del argumento depurado: 🔴 LA CONCLUSIÓN SE DESMORONA")

    # PESTAÑA 4: COMPONENTE JSON RAW
    with tab_json:
        st.json(data)
        st.download_button(
            label="📥 Descargar Auditoría Lógica (JSON)",
            data=json.dumps(data, indent=2, ensure_ascii=False),
            file_name="auditoria_falacias_filosoficas.json",
            mime="application/json"
        )


"""El célebre profesor de ética que defiende el altruismo no puede tener razón en sus teorías sobre la justicia social, puesto que todos sabemos que es un hombre huraño que trata fríamente a sus colegas de facultad. Las teorías deben juzgarse por quién las propone. Además, su libro afirma que si una sociedad es verdaderamente justa, la desigualdad económica se reduce sensiblemente; por lo tanto, dado que vemos que la desigualdad está disminuyendo en nuestra ciudad este año, podemos concluir con total certeza matemática que ya vivimos en una sociedad perfectamente justa. Negar esto es como negar que el sol calienta la tierra en verano.
"""
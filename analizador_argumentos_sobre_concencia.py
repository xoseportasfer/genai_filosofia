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
# PROMPT: TAXONOMÍA DE CHALMERS Y FILOSOFÍA DE LA MENTE COGNITIVA
# ──────────────────────────────────────────────────────────────────────────────

PROMPT_CONCIENCIA = """
Eres un filósofo analítico de la mente y un neurocientífico teórico experto en el Problema Difícil de la Conciencia de David Chalmers. Tu especialidad es auditar la coherencia metafísica y la solidez argumentativa de cualquier posición sobre los qualia y la experiencia fenoménica.

Tu tarea es evaluar el texto provisto y deconstruirlo bajo los estándares del debate contemporáneo.

INSTRUCCIÓN CRÍTICA DE ESTRUCTURA:
Responde ÚNICAMENTE con un objeto JSON válido.
No incluyas explicaciones externas, preámbulos ni bloques de markdown fuera del JSON.

Estructura obligatoria del JSON:
{{
  "clasificacion_chalmers": {{
    "posicion_principal": "Fisicalismo Eliminativo / Fisicalismo Tipo B / Funcionalismo / Dualismo de Propiedades / Panpsiquismo / Misterianismo / Idealismo",
    "justificacion_clasificacion": "Explicación de 2-3 frases de por qué los axiomas del texto encajan rigurosamente en esta escuela metafísica."
  }},
  
  "evaluacion_experimentos_mentales": [
    {{
      "test_estandar": "Zombies Filosóficos (Chalmers) / La habitación de Mary (Jackson) / La habitación china (Searle)",
      "sensibilidad_argumento": "Alta / Media / Inmune",
      "analisis_interaccion": "Explicación técnica de cómo la posición resiste, asimila o colapsa ante los vectores de este experimento mental específico."
    }}
  ],
  
  "vulnerabilidades_logicas": [
    {{
      "concepto_critico": "El núcleo ontológico comprometido (ej: Brecha explicativa, Emergentismo fuerte ininteligible, Ilusionismo radical contraintuitivo)",
      "descripcion_vulnerabilidad": "Análisis formal del punto donde la posición incurre en contradicciones internas o saltos de fe metafísicos."
    }}
  ],
  
  "informe_solidez": {{
    "puntuacion_coherencia": 0,
    "veredicto_epistemico": "Un resumen crítico definitivo sobre la viabilidad de la posición en el debate científico-filosófico moderno.",
    "paradoja_latente": "La tensión o paradoja que esta posición está obligada a aceptar para poder sostenerse."
  }}
}}

Notas métricas y de escala:
- 'puntuacion_coherencia' es un entero de 0 a 10 (0 = Totalmente contradictorio o inconsistente; 10 = Perfectamente blindado y consistente desde sus propios axiomas).
- Asegúrate de mapear los tres experimentos mentales obligatoriamente en la lista de 'evaluacion_experimentos_mentales'.
"""

def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile", 
        temperature=0.0,  # Temperatura en cero absoluto para blindar el rigor taxonómico y la repetibilidad
        model_kwargs={"response_format": {"type": "json_object"}}  # Forzar JSON nativo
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
    page_title="Analizador del Problema de la Conciencia",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 Analizador de Argumentos sobre la Conciencia")
st.caption("Escrutinio ontológico y mapeo metafísico en el espectro del Problema Difícil de David Chalmers.")

col1, col2 = col1, col2 = st.columns([2, 1])
with col1:
    st.markdown(
        "Ingresa una declaración, tesis o fragmento de un ensayo sobre la mente y el cerebro. "
        "El motor lógico identificará su escuela epistemológica, medirá su resistencia frente a los "
        "**tres experimentos mentales icónicos de la filosofía de la mente** y emitirá un veredicto de solidez."
    )
with col2:
    st.write("Motor analítico: `Llama 3.3 70B` vía **Groq JSON-Mode**")

st.markdown("## 1. Tesis o Texto sobre la Mente a Auditar")
input_text = st.text_area(
    label="Texto sobre la conciencia",
    label_visibility="collapsed",
    placeholder="Escribe o pega aquí la postura ontológica o el fragmento que deseas mapear...",
    height=180,
    key="mind_input_text"
)

st.markdown("---")

# ──────────────────────────────────────────────────────────────────────────────
# EJECUCIÓN DEL ANÁLISIS METAFÍSICO
# ──────────────────────────────────────────────────────────────────────────────

if st.button("🧠 Evaluar Naturaleza de la Conciencia", type="primary", disabled=not input_text):
    with st.spinner("Ubicando coordenadas ontológicas y calculando resistencia a los qualia..."):
        llm = load_llm()
        
        prompt_ready = PROMPT_CONCIENCIA + f"\n\nTEXTO A ANALIZAR:\n{input_text}"
        
        response = llm.invoke([HumanMessage(content=prompt_ready)])
        data = parse_json(response.content)

    if not data:
        st.error("Error en el mapeo ontológico. El modelo no pudo estructurar la matriz semántica bajo el esquema esperado.")
        st.stop()

    st.success("✅ Cartografía e informe de solidez finalizados.")

    # ── RESUMEN CLASIFICATORIO PRINCIPAL ──────────────────────────────────────
    st.markdown("### 📊 Clasificación Metafísica (Matriz Chalmers)")
    
    clasif = data.get("clasificacion_chalmers", {})
    posicion = clasif.get("posicion_principal", "No determinada")
    
    col_pos, col_score = st.columns([2, 1])
    with col_pos:
        st.subheader(f"🛡️ Escuela: `{posicion}`")
        st.info(clasif.get("justificacion_clasificacion", ""))
    with col_score:
        informe = data.get("informe_solidez", {})
        score = informe.get("puntuacion_coherencia", 5)
        st.metric(label="Índice de Coherencia Interna", value=f"{score} / 10")

    st.markdown("---")

    # ── PANELES INTERACTIVOS INTERFAZ DE PESTAÑAS ────────────────────────────
    tab_tests, tab_vulnerabilidades, tab_veredicto, tab_json = st.tabs([
        "🔬 Resistencia a Experimentos Mentales",
        "⚠️ Vulnerabilidades Ontológicas",
        "⚖️ Veredicto Epistémico y Paradoja",
        "📦 Datos Crudos (JSON)"
    ])

    # PESTAÑA 1: EXPERIMENTOS MENTALES CLÁSICOS
    with tab_tests:
        st.markdown("#### Comportamiento frente a los Test Estándar de la Filosofía de la Mente")
        experimentos = data.get("evaluacion_experimentos_mentales", [])
        
        if experimentos:
            for exp in experimentos:
                sensibilidad = exp.get("sensibilidad_argumento", "Media")
                
                # Asignación visual de tags según vulnerabilidad
                if "Alta" in sensibilidad:
                    badge = "🔴 VULNERABLE"
                elif "Media" in sensibilidad:
                    badge = "🟡 SENSIBLE"
                else:
                    badge = "🟢 INMUNE / ASIMILADO"
                    
                with st.expander(f"🔮 {exp.get('test_estandar', 'Experimento')} — {badge}"):
                    st.write(exp.get("analisis_interaccion", ""))
        else:
            st.info("No se devolvieron datos analíticos sobre los test estándar.")

    # PESTAÑA 2: VULNERABILIDADES LÓGICAS
    with tab_vulnerabilidades:
        st.markdown("#### Puntos Ciegos y Brechas Lógicas Detectadas")
        fallos = data.get("vulnerabilidades_logicas", [])
        
        if fallos:
            for f in fallos:
                with st.chat_message("user", avatar="⚠️"):
                    st.markdown(f"**Foco Crítico:** `{f.get('concepto_critico', 'Metafísica')}`")
                    st.error(f.get("descripcion_vulnerabilidad", ""))
        else:
            st.success("🎉 La posición no muestra contradicciones lógicas evidentes en su andamiaje conceptual primario.")

    # PESTAÑA 3: INFORME DE SOLIDEZ FINAL
    with tab_veredicto:
        st.markdown("#### Evaluación Epistémica Conclusiva")
        informe = data.get("informe_solidez", {})
        
        st.warning(f"**Veredicto:** {informe.get('veredicto_epistemico', '')}")
        
        st.markdown("##### 📌 La Paradoja Obligatoria:")
        st.markdown(
            f"<div style='background-color:#ffe6ff; padding:15px; border-radius:5px; color:#400040; border-left:5px solid #cc00cc;'>"
            f"<i>{informe.get('paradoja_latente', 'No registrada.')}</i>"
            f"</div>", 
            unsafe_allow_html=True
        )

    # PESTAÑA 4: JSON RAW
    with tab_json:
        st.json(data)
        st.download_button(
            label="📥 Descargar Informe Ontológico (JSON)",
            data=json.dumps(data, indent=2, ensure_ascii=False),
            file_name="auditoria_conciencia_chalmers.json",
            mime="application/json"
        )


"""Aunque aceptemos que la neurobiología cartografía a la perfección los correlatos físicos de los impulsos eléctricos en la corteza cerebral, ningún mapa de disparo neuronal en tercera persona explica por qué la experiencia de ver el color azul se siente de la forma en que se siente desde una perspectiva interna. Los procesos físicos y cognitivos explican las funciones, el acceso a la información y el comportamiento (los problemas fáciles), pero la experiencia fenoménica subjetiva —los qualia— representa una propiedad fundamental e irreducible del universo que no puede ser deducida a partir de la mera organización material de átomos inertes."""
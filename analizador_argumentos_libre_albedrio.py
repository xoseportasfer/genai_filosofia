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
# PROMPT: METAFÍSICA DE LA ACCIÓN Y MAPA DEL LIBRE ALBEDRÍO
# ──────────────────────────────────────────────────────────────────────────────

PROMPT_LIBRE_ALBEDRIO = """
Eres un filósofo analítico especialista en Metafísica de la Acción y Filosofía de la Mente. Tu área de peritaje es evaluar las posiciones sobre la voluntad humana, el determinismo físico y la responsabilidad moral, enfrentándolas a los dilemas clásicos de la causalidad.

Tu tarea es ejecutar un examen analítico absoluto del texto o argumento provisto.

INSTRUCCIÓN CRÍTICA DE ESTRUCTURA:
Responde ÚNICAMENTE con un objeto JSON válido.
No incluyas texto explicativo, introducciones ni bloques de markdown fuera del JSON.

Estructura obligatoria del JSON:
{{
  "diagnostico_metafisico": "Un párrafo de 3-4 frases que sintetice el núcleo de la postura evaluada, explicando cómo concibe la relación básica entre las leyes de la naturaleza y la capacidad de actuar de otro modo.",
  
  "clasificacion_espectro": {{
    "posicion_principal": "Determinismo Duro / Compatibilismo Clásico / Compatibilismo de Frankfurt / Libertarismo Agente-Causal / Libertarismo de Eventos / Incompatibilismo Duro",
    "justificacion_clasificacion": "Explicación de 2-3 frases de por qué los axiomas del texto encajan rigurosamente en esta etiqueta conceptual.",
    "definicion_libertad_presupuesta": "La definición implícita de libertad que usa el autor (ej: Ausencia de coacción externa, Capacidad alternativa en bifurcaciones ontológicas, Autodeterminación racional)."
  }},
  
  "compromisos_metafisicos_implicitos": [
    {{
      "concepto": "Ej: Causalidad no física, Indeterminismo cuántico macroscópico, Clausura causal del universo, Principio de Posibilidades Alternativas (PAP)",
      "estado_compromiso": "Presupuesto / Rechazado / Mitigado",
      "explicacion": "Análisis de por qué la postura necesita asumir o negar este concepto metafísico para mantener su coherencia interna."
    }}
  ],
  
  "estres_argumentos_estandar": [
    {{
      "argumento_test": "Argumento de las Consecuencias de van Inwagen / Argumento de la Suerte (Luck Argument) / Dilema de Hume (Determinismo vs Azar) / Casos tipo Frankfurt (Responsabilidad sin PAP)",
      "nivel_resistencia": "Inmune / Vulnerable / Neutral",
      "dictamen_logico": "Explicación técnica de cómo la teoría colapsa, responde o sortea este desafío lógico específico del debate."
    }}
  ],
  
  "informe_solidez": {{
    "puntuacion_coherencia": 0,
    "veredicto_epistemico": "Un resumen crítico definitivo sobre la viabilidad y consistencia de la posición en el debate metafísico moderno.",
    "coste_ontologico": "El precio conceptual o absurdo aparente que esta posición está obligada a aceptar para poder sostenerse en pie."
  }}
}}

Notas métricas y de escala:
- 'puntuacion_coherencia' es un entero de 0 a 10 (0 = Totalmente contradictorio o con lagunas lógicas severas; 10 = Perfectamente blindado y consistente desde sus propios axiomas).
- Es obligatorio mapear los 4 argumentos del debate listados en 'estres_argumentos_estandar'.
"""

def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile", 
        temperature=0.0,  # Rigor analítico máximo y repetibilidad taxonómica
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
    page_title="Analizador de Libre Albedrío",
    page_icon="🔮",
    layout="wide"
)

st.title("🔮 Analizador de Argumentos sobre el Libre Albedrío")
st.caption("Escrutinio metafísico, compromisos implícitos de causalidad y test de estrés en la Filosofía de la Acción.")

col1, col2 = st.columns([2, 1])
with col1:
    st.markdown(
        "Introduce una tesis, declaración o fragmento de un ensayo sobre el libre albedrío, el determinismo o la responsabilidad moral. "
        "El motor lógico identificará su etiqueta conceptual exacta, extraerá sus **compromisos metafísicos ocultos** "
        "y medirá su resistencia ante los contraargumentos más destructivos de la disciplina."
    )
with col2:
    st.write("Arquitectura analítica: `Llama 3.3 70B` vía **Groq JSON-Mode**")

st.markdown("## 1. Declaración o Postura Metafísica a Auditar")
input_text = st.text_area(
    label="Postura sobre el libre albedrío",
    label_visibility="collapsed",
    placeholder="Escribe o pega aquí el argumento que deseas someter a prueba...",
    height=150,
    key="freewill_input_text"
)

st.markdown("---")

# ──────────────────────────────────────────────────────────────────────────────
# PROCESAMIENTO LOGÍSTICO-FILOSÓFICO
# ──────────────────────────────────────────────────────────────────────────────

if st.button("🔮 Auditar Voluntad y Causalidad", type="primary", disabled=not input_text):
    with st.spinner("Desensamblando cadenas causales y evaluando el Principio de Posibilidades Alternativas..."):
        llm = load_llm()
        
        prompt_ready = PROMPT_LIBRE_ALBEDRIO + f"\n\nTEXTO A ANALIZAR:\n{input_text}"
        
        response = llm.invoke([HumanMessage(content=prompt_ready)])
        data = parse_json(response.content)

    if not data:
        st.error("No se ha podido procesar la auditoría metafísica. Comprueba el formato de entrada o la respuesta de la API.")
        st.stop()

    st.success("✅ Examen ontológico completado.")

    # ── BLOQUE 1: UBICACIÓN EN EL ESPECTRO Y COHERENCIA ───────────────────────
    st.markdown("### 📊 Posición en el Espectro Metafísico")
    st.info(data.get("diagnostico_metafisico", "Diagnóstico no disponible."))
    
    espectro = data.get("clasificacion_espectro", {})
    informe = data.get("informe_solidez", {})
    
    col_pos, col_def, col_score = st.columns(3)
    with col_pos:
        st.markdown("**Clasificación Doctrinaria:**")
        st.subheader(f"`{espectro.get('posicion_principal', 'No determinada')}`")
        st.caption(espectro.get("justificacion_clasificacion", ""))
    with col_def:
        st.markdown("**Definición de Libertad Operativa:**")
        st.subheader(f"🗣️ {espectro.get('definicion_libertad_presupuesta', 'No especificada')}")
    with col_score:
        score = informe.get("puntuacion_coherencia", 5)
        st.metric(label="Índice de Coherencia Interna", value=f"{score} / 10")

    st.markdown("---")

    # ── PANELES INTERACTIVOS DE DESGLOSE INTERFAZ ─────────────────────────────
    tab_estres, tab_compromisos, tab_veredicto, tab_json = st.tabs([
        "🔬 Test de Estrés (Argumentos Estándar)",
        "⚠️ Axiomas y Compromisos Implícitos",
        "⚖️ Veredicto Epistémico y Coste Ontológico",
        "📦 Datos Crudos (JSON)"
    ])

    # PESTAÑA 1: ARGUMENTOS ESTÁNDAR DEL DEBATE
    with tab_estres:
        st.markdown("#### Resistencia a las Objeciones de la Filosofía Analítica de la Acción")
        argumentos = data.get("estres_argumentos_estandar", [])
        
        if argumentos:
            for arg in argumentos:
                resistencia = arg.get("nivel_resistencia", "Neutral")
                
                if "Vulnerable" in resistencia:
                    badge = "🚨 VULNERABLE"
                elif "Inmune" in resistencia:
                    badge = "🟢 INMUNE"
                else:
                    badge = "🟡 NEUTRAL"
                    
                with st.expander(f"⚖️ {arg.get('argumento_test', 'Argumento')} — {badge}"):
                    st.write(arg.get("dictamen_logico", ""))
        else:
            st.info("No se generó el desglose de estrés argumental.")

    # PESTAÑA 2: COMPROMISOS METAFÍSICOS OCULTOS
    with tab_compromisos:
        st.markdown("#### Presupuestos Ontológicos Necesarios")
        st.write("Para sostener su tesis de forma lógica, la teoría está obligada a aceptar o rechazar los siguientes postulados del universo:")
        
        compromisos = data.get("compromisos_metafisicos_implicitos", [])
        if compromisos:
            for comp in compromisos:
                estado = comp.get("estado_compromiso", "Presupuesto")
                avatar_box = "🔓" if "Presupuesto" in estado else "🔒"
                
                with st.chat_message("user", avatar=avatar_box):
                    st.markdown(f"**Concepto:** `{comp.get('concepto', 'Metafísica')}` — **[{estado.upper()}]**")
                    st.info(comp.get("explicacion", ""))
        else:
            st.info("No se aislaron compromisos metafísicos explícitos.")

    # PESTAÑA 3: INFORME DE SOLIDEZ Y COSTE
    with tab_veredicto:
        st.markdown("#### Evaluación Epistémica Conclusiva")
        st.warning(f"**Veredicto:** {informe.get('veredicto_epistemico', '')}")
        
        st.markdown("##### 💸 El Coste Ontológico Obligatorio:")
        st.markdown(
            f"<div style='background-color:#fff2e6; padding:15px; border-radius:5px; color:#663300; border-left:5px solid #ff8000;'>"
            f"<i>{informe.get('coste_ontologico', 'No registrado.')}</i>"
            f"</div>", 
            unsafe_allow_html=True
        )

    # PESTAÑA 4: COMPONENTE JSON RAW
    with tab_json:
        st.json(data)
        st.download_button(
            label="📥 Descargar Informe Metafísico (JSON)",
            data=json.dumps(data, indent=2, ensure_ascii=False),
            file_name="auditoria_libre_albedrio.json",
            mime="application/json"
        )

"""Aunque aceptemos que el universo físico está regido por leyes causales estrictas y que cada uno de nuestros estados cerebrales y deseos actuales está completamente determinado por eventos del pasado antecedente, la noción de libertad sigue intacta siempre y cuando nuestras acciones fluyan directamente de nuestros propios procesos de deliberación interna y deseos de segundo orden. Que una acción esté determinada no significa que estemos coaccionados o encadenados; somos libres porque actuamos en sintonía con quienes elegimos ser, incluso si la posibilidad de bifurcación ontológica física al momento de actuar fuera una mera ilusión."""
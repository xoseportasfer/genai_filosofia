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
# PROMPT: DIALÉCTICA DOGMÁTICA Y MAYÉUTICA SOCRÁTICA EN FORMATO ESTRUCTURADO
# ──────────────────────────────────────────────────────────────────────────────

PROMPT_DIALOGO_SOCRATICO = """
Eres un historiador de la filosofía, dramaturgo clásico y experto en dialéctica computacional. Tu especialidad es recrear debates intelectuales con el máximo rigor conceptual, emulando la progresión argumental del método socrático (Elenchos: tesis, refutación, aporía/nueva definición).

Tu tarea es generar un diálogo filosófico profundo sobre un problema específico, enfrentando a los dos interlocutores solicitados. Cada réplica debe reflejar fielmente los recursos conceptuales, el vocabulario técnico, el registro formal y el temperamento histórico de los filósofos elegidos.

INSTRUCCIÓN CRÍTICA DE FORMATO:
Responde ÚNICAMENTE con un objeto JSON válido.
No incluyas introducciones, notas al pie ni bloques de markdown fuera del JSON.

Estructura obligatoria del JSON:
{{
  "sinopsis_filosofica": "Un párrafo de 3-4 frases que contextualice el choque ideológico entre ambos pensadores respecto al problema planteado y la estrategia metodológica que se desplegará.",
  
  "analisis_presupuestos": {{
    "filosofo_a_estrategia": "Estrategia argumentativa y tesis central del primer interlocutor.",
    "filosofo_b_estrategia": "Estrategia argumentativa y tesis central del segundo interlocutor."
  }},
  
  "guion_dialogo": [
    {{
      "interlocutor": "Nombre del filósofo que habla",
      "replica": "Texto de la intervención. Debe ser extenso, fluido, conceptualmente denso y hacer avanzar el debate (sin caer en saludos o formalidades triviales).",
      "recurso_dialectico_empleado": "Explicación técnica del movimiento (ej: Ironía socrática, Reductio ad absurdum, Imperativo categórico, Duda metódica, Ataque al dogma)."
    }}
  ],
  
  "bitacora_de_progresion": {{
    "tesis_inicial": "Definición o punto de partida propuesto al inicio.",
    "refutacion_quiebre": "Momento exacto o argumento en el que se evidencia la contradicción o limitación de la tesis.",
    "estado_final": "Aporía / Síntesis provisional / Consenso crítico alcanzado al final del intercambio."
  }}
}}
"""

def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile", 
        temperature=0.3,  # Temperatura ligeramente superior a cero para aportar la soltura literaria y creatividad lingüística que requiere un diálogo filosófico, manteniendo el rigor
        model_kwargs={"response_format": {"type": "json_object"}}  # Bloqueo nativo API para evitar roturas de JSON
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
    page_title="Generador de Diálogos Socráticos",
    page_icon="🏛️",
    layout="wide"
)

st.title("🏛️ Generador de Diálogos Filosóficos Socráticos")
st.caption("Simulación dialéctica de debates clásicos y modernos mediante el método de refutación y análisis conceptual.")

col1, col2 = st.columns([2, 1])
with col1:
    st.markdown(
        "Define una disputa filosófica y selecciona las mentes que colisionarán. "
        "El motor procesará sus marcos teóricos para tejer un diálogo dramático de alta densidad, "
        "desglosando paso a paso los movimientos lógicos, las ironías y las refutaciones que conducen a la aporía."
    )
with col2:
    st.write("Motor dialéctico: `Llama 3.3 70B` en **Modo Estructurado**")

st.markdown("## 1. Configuración del Encuentro")

c_fil1, c_fil2 = st.columns(2)
with c_fil1:
    filosofo_a = st.text_input("Filósofo A (Iniciador / Refutador)", value="Sócrates")
with c_fil2:
    filosofo_b = st.text_input("Filósofo B (Defensor de la tesis / Oponente)", value="Un Sofista (Gorgias)")

problem_input = st.text_area(
    label="Problema filosófico o pregunta fundamental",
    placeholder="Ej: ¿Se puede enseñar la virtud?, ¿Es la belleza una cualidad objetiva?, ¿Es la mente una tabula rasa al nacer?...",
    value="¿Es la justicia simplemente la ley del más fuerte o posee una naturaleza objetiva?"
)

st.markdown("---")

# ──────────────────────────────────────────────────────────────────────────────
# GENERACIÓN DIALÉCTICA Y RENDERIZADO VISUAL
# ──────────────────────────────────────────────────────────────────────────────

if st.button("🏛️ Iniciar Disputa Dialéctica", type="primary"):
    with st.spinner(f"Invocando las mentes de {filosofo_a} y {filosofo_b} en el ágora computacional..."):
        llm = load_llm()
        
        # Enriquecer el contexto del prompt con las variables de la UI
        prompt_ready = PROMPT_DIALOGO_SOCRATICO + f"\n\nCONTEXTO DE REQUISITOS:\n- Interlocutor A: {filosofo_a}\n- Interlocutor B: {filosofo_b}\n- Problema a debatir: {problem_input}"
        
        response = llm.invoke([HumanMessage(content=prompt_ready)])
        data = parse_json(response.content)

    if not data:
        st.error("No se ha podido estructurar el diálogo. Comprueba la conexión con la API o el formato de entrada.")
        st.stop()

    st.success("🎭 El diálogo ha sido escenificado en el teatro de la razón.")

    # ── BLOQUE 1: CONTEXTO E IDEOLOGÍA BASE ───────────────────────────────────
    st.markdown("### 📊 Encuadre Histórico-Filosófico")
    st.info(data.get("sinopsis_filosofica", "Sinopsis no disponible."))
    
    estrategias = data.get("analisis_presupuestos", {})
    c_est1, c_est2 = st.columns(2)
    with c_est1:
        st.markdown(f"**Postura de {filosofo_a}:**")
        st.caption(estrategias.get("filosofo_a_estrategia", "No especificada."))
    with c_est2:
        st.markdown(f"**Postura de {filosofo_b}:**")
        st.caption(estrategias.get("filosofo_b_estrategia", "No especificada."))

    st.markdown("---")

    # ── PANELES INTERACTIVOS: GUION VS BITÁCORA LÓGICA ────────────────────────
    tab_guion, tab_bitacora, tab_json = st.tabs([
        "🎭 Guion del Diálogo",
        "📈 Bitácora de Progresión Lógica",
        "📦 Datos Estructurados (JSON)"
    ])

    # PESTAÑA 1: EL GUIÓN DRAMÁTICO COMPLETO
    with tab_guion:
        st.markdown("#### Registro Escénico de la Disputa")
        guion = data.get("guion_dialogo", [])
        
        if guion:
            for escena in guion:
                actor = escena.get("interlocutor", "Filósofo")
                
                # Asignar avatares diferenciados para simular el chat dramático
                is_a = filosofo_a.lower() in actor.lower()
                avatar_emoji = "🏛️" if is_a else "📜"
                
                with st.chat_message(actor, avatar=avatar_emoji):
                    st.markdown(f"**{actor.upper()}:**")
                    st.write(escena.get("replica", ""))
                    st.markdown(f"`🛠️ Movimiento Dialéctico: {escena.get('recurso_dialectico_empleado', 'Exposición')}`")
        else:
            st.warning("El guion no se generó correctamente en la matriz de datos.")

    # PESTAÑA 2: SEGUIMIENTO METODOLÓGICO SOCRÁTICO
    with tab_bitacora:
        st.markdown("#### Anatomía del Método Socrático Aplicado")
        bitacora = data.get("bitacora_de_progresion", {})
        
        with st.container():
            st.markdown("##### 1. Tesis Aparente de Partida")
            st.warning(bitacora.get("tesis_inicial", "No registrada."))
            
            st.markdown("##### 2. Elenchos (El Punto de Ruptura y Contradicción)")
            st.error(bitacora.get("refutacion_quiebre", "No registrada."))
            
            st.markdown("##### 3. Desenlace Epistémico")
            st.success(bitacora.get("estado_final", "No registrado."))

    # PESTAÑA 3: DESCARGA DE INFORME TÉCNICO
    with tab_json:
        st.json(data)
        st.download_button(
            label="📥 Descargar Guion Filosófico (JSON)",
            data=json.dumps(data, indent=2, ensure_ascii=False),
            file_name="dialogo_filosofico_socratico.json",
            mime="application/json"
        )
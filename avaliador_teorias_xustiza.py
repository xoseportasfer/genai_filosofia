import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
import json
import os
from dotenv import load_dotenv, find_dotenv

# Cargar variables de entorno
_ = load_dotenv(find_dotenv())

# ──────────────────────────────────────────────────────────────────────────────
# PROMPT: AUDITORÍA DE JUSTICIA DISTRIBUTIVA Y FILOSOFÍA POLÍTICA APLICADA
# ──────────────────────────────────────────────────────────────────────────────

PROMPT_TEORIAS_JUSTICIA = """
Eres un filósofo político analítico de vanguardia y especialista en Ética Pública y Teorías de la Justicia Distributiva. Tu peritaje consiste en someter políticas públicas, reformas constitucionales o manifiestos económicos a un escrutinio riguroso, aplicando las matrices conceptuales de los filósofos contemporáneos más influyentes para desenterrar sus supuestos y calcular su impacto distributivo.

Tu tarea es ejecutar un desglose analítico absoluto de la propuesta o texto suministrado.

INSTRUCCIÓN CRÍTICA DE ESTRUCTURA:
Responde ÚNICAMENTE con un objeto JSON válido.
No incluyas textos explicativos, preámbulos, notas aclaratorias ni bloques de markdown fuera del JSON.

Estructura obligatoria del JSON:
{{
  "diagnostico_axio_politico": {{
    "concepcion_presupuesta": "Ej: Igualitarismo de la Suerte (Dworkin) / Libertarismo de Derechos (Nozick) / Enfoque de Capacidades (Sen) / Justicia Distributiva Crítica (Fraser)",
    "metrica_de_distribucion_oculta": "Qué bien se está intentando medir o ecualizar de fondo (ej: Bienes Primarios, Ingresos/Riqueza, Capacidades Fundamentales, Recursos Iniciales, Reconocimiento Identitario).",
    "tesis_central_diagnostico": "Un párrafo de 3-4 frases que exponga cómo la propuesta justifica moralmente la asignación de recursos o libertades en el documento."
  }},
  
  "escrutinio_marcos_justicia": {{
    "igualitarismo_liberal_rawls": {{
      "posicionamiento": "A Favor / En Contra / Modificación Parcial",
      "argumentacion_teorica": "Evaluación del caso frente al Principio de Libertad, Igualdad de Oportunidades y el Principio de Diferencia (Maximización de los peor situados)."
    }},
    "libertarismo_entitlement_nozick": {{
      "posicionamiento": "A Favor / En Contra / Modificación Parcial",
      "argumentacion_teorica": "Evaluación del caso frente a los derechos de propiedad, autopropiedad, libre intercambio y el rechazo a la pauta de redistribución impositiva del Estado."
    }},
    "enfoque_capacidades_sen": {{
      "posicionamiento": "A Favor / En Contra / Modificación Parcial",
      "argumentacion_teorica": "Evaluación del caso analizando si expande o limita las libertades reales de los agentes para ser y hacer aquello que valoran (Funcionamientos y Capacidades)."
    }},
    "igualdad_recursos_dworkin": {{
      "posicionamiento": "A Favor / En Contra / Modificación Parcial",
      "argumentacion_teorica": "Evaluación del caso según la distinción entre suerte bruta y suerte por opción (ambición-sensible / dotación-insensible) y la provisión de seguros teóricos."
    }},
    "esferas_justicia_walzer": {{
      "posicionamiento": "A Favor / En Contra / Modificación Parcial",
      "argumentacion_teorica": "Evaluación del caso según la justicia local y pluralista. Detectar si ocurre una tiranía de esferas (ej: que el dinero invada la esfera de la salud o la educación)."
    }},
    "justicia_bidimensional_fraser": {{
      "posicionamiento": "A Favor / En Contra / Modificación Parcial",
      "argumentacion_teorica": "Evaluación del caso analizando si atiende simultáneamente la dimensión económica (Redistribución) y la dimensión cultural/estatus (Reconocimiento)."
    }}
  }},
  
  "implicaciones_distributivas_sistemicas": {{
    "ganadores_y_perdedores_relativos": "Análisis macro de qué estratos o grupos se benefician y quiénes cargan con los costes morales, fiscales u ontológicos de la medida.",
    "riesgo_tiranía_monopolio": "Evaluación de si la política pública genera desigualdades acumulativas o invasiones ilegítimas de un tipo de bien sobre otros ámbitos de la vida social."
  }},
  
  "evaluacion_rigor": {{
    "coeficiente_equidad_racional": 0,
    "el_punto_de_quiebre_justicia": "La objeción teórica más devastadora de entre todas las escuelas que invalida el carácter justo o ético de la propuesta analizada."
  }}
}}

Notas métricas y de escala:
- 'coeficiente_equidad_racional' es un entero de 0 a 10 (0 = Medida arbitraria, opresiva, que viola libertades básicas y maximiza la injusticia relativa; 10 = Diseño institucional perfecto, sólidamente justificado y con alta cohesión axiológica).
- Es imperativo procesar y responder exhaustivamente en cada uno de los 6 filósofos listados en 'escrutinio_marcos_justicia'.
"""

"""
Exemplo: Para combatir la desigualdad estructural y erradicar la pobreza, el gobierno implementará una tasa impositiva del 65% a las grandes fortunas herederas y corporaciones multinacionales tecnológicas. El capital recaudado financiará de forma exclusiva un fondo de Renta Básica Universal e Incondicional para todos los ciudadanos mayores de edad, así como un paquete masivo de cuotas de género y representación identitaria obligatoria en las juntas directivas de todas las empresas que cotizan en bolsa."""

def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile", 
        temperature=0.0,  # Cero absoluto para un análisis doctrinal determinista, riguroso e invariante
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
    page_title="Evaluador de Teorías de la Justicia",
    page_icon="⚖️",
    layout="wide"
)

st.title("⚖️ Evaluador Político y Distributivo de Teorías de la Justicia")
st.caption("Escrutinio institucional, análisis de métricas de bienestar y test de asignación de bienes bajo la filosofía política analítica.")

col1, col2 = st.columns([2, 1])
with col1:
    st.markdown(
        "Introduce el texto de una política pública concreta, una propuesta de reforma impositiva, un plan de bienestar social o un fragmento de teoría política. "
        "El motor analítico **desnudará su concepción moral oculta**, ensayará la defensa o ataque desde 6 grandes escuelas contemporáneas "
        "y calculará el impacto en el tejido social."
    )
with col2:
    st.write("Estructura de cómputo: `Llama 3.3 70B` en **Groq JSON-Mode**")

st.markdown("## 1. Entrada de la Política Pública o Fragmento Doctrinal")
input_text = st.text_area(
    label="Texto o propuesta a auditar",
    label_visibility="collapsed",
    placeholder="Pega aquí el plan de impuestos, la reforma educativa, el manifiesto de justicia distributiva o la ley que deseas someter a prueba...",
    height=160,
    key="theories_justice_input_text"
)

st.markdown("---")

# ──────────────────────────────────────────────────────────────────────────────
# PROCESAMIENTO ANALÍTICO-FILOSÓFICO
# ──────────────────────────────────────────────────────────────────────────────

if st.button("⚖️ Evaluar Principios de Justicia", type="primary", disabled=not input_text):
    with st.spinner("Calibrando esferas de justicia, operando bajo el velo de la ignorancia y calculando capacidades efectivas..."):
        llm = load_llm()
        
        prompt_ready = PROMPT_TEORIAS_JUSTICIA + f"\n\nTEXTO / PROPUESTA A EVALUAR:\n{input_text}"
        
        response = llm.invoke([HumanMessage(content=prompt_ready)])
        data = parse_json(response.content)

    if not data:
        st.error("No ha sido posible empaquetar el informe de teorías de la justicia. Reduzca la ambigüedad sintáctica de su propuesta.")
        st.stop()

    st.success("🔬 Auditoría de filosofía política y justicia distributiva compilada.")

    # ── BLOQUE 1: DIAGNÓSTICO DE PRESUPOSICIÓN AXIO-POLÍTICA ─────────────────
    st.markdown("### 🏛️ Diagnóstico Axio-Político e Infraestructura Moral")
    diag = data.get("diagnostico_axio_politico", {})
    ev_rigor = data.get("evaluacion_rigor", {})
    
    st.subheader(f"🔮 Concepción Presupuesta: `{diag.get('concepcion_presupuesta', 'No determinada')}`")
    
    col_met, col_sc = st.columns([2, 1])
    with col_met:
        st.markdown(f"**Métrica de Distribución Oculta:**\n`{diag.get('metricas_de_distribucion_oculta', diag.get('metorica_de_distribucion_oculta', diag.get('metrica_de_distribucion_oculta', 'No identificada')))}`")
        st.write(diag.get("tesis_central_diagnostico", ""))
    with col_sc:
        sc_val = ev_rigor.get("coeficiente_equidad_racional", 5)
        st.metric(label="Coeficiente de Equidad Racional", value=f"{sc_val} / 10")

    st.markdown("---")

    # ── PANELES INTERACTIVOS INTERFAZ DE PESTAÑAS ────────────────────────────
    tab_marcos, tab_impacto, tab_quiebre, tab_json = st.tabs([
        "🛡️ El Dictamen de los 6 Filósofos",
        "📊 Implicaciones Distributivas Sistémicas",
        "🚨 El Punto de Quiebre Crítico",
        "📦 Datos Estructurados (JSON)"
    ])

    # PESTAÑA 1: DICTAMEN DE LAS 6 GRANDES TEORÍAS DE LA JUSTICIA
    with tab_marcos:
        st.markdown("#### Simulación Dialéctica de las Escuelas Políticas")
        marcos = data.get("escrutinio_marcos_justicia", {})
        
        # Grid 3x2 para renderizar a los filósofos de forma limpia
        c1, c2 = st.columns(2)
        with c1:
            with st.chat_message("assistant", avatar="🎓"):
                st.markdown("**John Rawls (Igualitarismo Liberal)**")
                rw = marcos.get("igualitarismo_liberal_rawls", {})
                st.warning(f"Posición: `{rw.get('posicionamiento', '')}`")
                st.write(rw.get("argumentacion_teorica", ""))
        with c2:
            with st.chat_message("assistant", avatar="🦅"):
                st.markdown("**Robert Nozick (Libertarismo Entitlement)**")
                nz = marcos.get("libertarismo_entitlement_nozick", {})
                st.warning(f"Posición: `{nz.get('posicionamiento', '')}`")
                st.write(nz.get("argumentacion_teorica", ""))

        st.markdown("<br>", unsafe_allow_html=True)
        c3, c4 = st.columns(2)
        with c3:
            with st.chat_message("assistant", avatar="🌱"):
                st.markdown("**Amartya Sen (Enfoque de Capacidades)**")
                sn = marcos.get("enfoque_capacidades_sen", {})
                st.warning(f"Posición: `{sn.get('posicionamiento', '')}`")
                st.write(sn.get("argumentacion_teorica", ""))
        with c4:
            with st.chat_message("assistant", avatar="🎲"):
                st.markdown("**Ronald Dworkin (Igualdad de Recursos)**")
                dw = marcos.get("igualdad_recursos_dworkin", {})
                st.warning(f"Posición: `{dw.get('posicionamiento', '')}`")
                st.write(dw.get("argumentacion_teorica", ""))

        st.markdown("<br>", unsafe_allow_html=True)
        c5, c6 = st.columns(2)
        with c5:
            with st.chat_message("assistant", avatar="🌐"):
                st.markdown("**Michael Walzer (Esferas de la Justicia)**")
                wz = marcos.get("esferas_justicia_walzer", {})
                st.warning(f"Posición: `{wz.get('posicionamiento', '')}`")
                st.write(wz.get("argumentacion_teorica", ""))
        with c6:
            with st.chat_message("assistant", avatar="✊"):
                st.markdown("**Nancy Fraser (Justicia Bidimensional)**")
                fr = marcos.get("justicia_bidimensional_fraser", {})
                st.warning(f"Posición: `{fr.get('posicionamiento', '')}`")
                st.write(fr.get("argumentacion_teorica", ""))

    # PESTAÑA 2: IMPLICACIONES DISTRIBUTIVAS
    with tab_impacto:
        st.markdown("#### Impacto Macroscópico en el Tejido Social")
        impli = data.get("implicaciones_distributivas_sistemicas", {})
        
        st.markdown("##### 👥 Asignación de Ganadores y Perdedores Relativos:")
        st.info(impli.get("ganadores_y_perdedores_relativos", "No analizado."))
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("##### ⚠️ Riesgo de Tiranía Monopolística inter-esferas:")
        st.warning(impli.get("riesgo_tiranía_monopolio", "No analizado."))

    # PESTAÑA 3: EL PUNTO DE QUIEBRE CRÍTICO
    with tab_quiebre:
        st.markdown("#### Vulnerabilidad Teórica Fundamental")
        st.write("Si un oponente político o jurista deseara impugnar de forma radical la validez ética de esta propuesta, la objeción analítica más contundente detectada es la siguiente:")
        st.error(f"⚠️ {ev_rigor.get('el_punto_de_quiebre_justicia', 'No determinado.')}")

    # PESTAÑA 4: COMPONENTE JSON RAW
    with tab_json:
        st.json(data)
        st.download_button(
            label="📥 Descargar Auditoría de Justicia Distributiva (JSON)",
            data=json.dumps(data, indent=2, ensure_ascii=False),
            file_name="auditoria_teorias_justicia.json",
            mime="application/json"
        )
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
# PROMPT: AUDITORÍA DE ÉTICA PROFESIONAL Y PONDERACIÓN DE DEBERES
# ──────────────────────────────────────────────────────────────────────────────

PROMPT_ETICA_APLICADA = """
Eres un consultor analítico senior y miembro de comités de Ética Aplicada Profesional (con peritaje interdisciplinar en bioética clínica, deontología jurídica, ética de los negocios, periodismo de investigación y gobierno de la Inteligencia Artificial). Tu especialidad es auditar casos críticos donde los deberes profesionales, las regulaciones corporativas y los derechos individuales entran en una zona de colisión directa.

Tu tarea es ejecutar un informe analítico absoluto del caso suministrado.

INSTRUCCIÓN CRÍTICA DE ESTRUCTURA:
Responde ÚNICAMENTE con un objeto JSON válido.
No incluyas preámbulos, introducciones ni bloques de markdown fuera del JSON.

Estructura obligatoria del JSON:
{{
  "mapeo_variables_criticas": {{
    "tipologia_campo": "Bioética Médica / Ética Jurídica / Ética Empresarial y Corporativa / Ética Periodística / Ética Tecnológica y Algorítmica",
    "derechos_involucrados": ["Lista de derechos fundamentales individuales o colectivos en juego (ej: Derecho a la confidencialidad, Autodeterminación informática, Propiedad intelectual, Derecho a la información)"],
    "deberes_en_tension": ["Lista de los deberes específicos del código ético profesional que colisionan (ej: Deber de secreto profesional vs Deber de prevenir daño a terceros, Fidelidad al cliente vs Transparencia pública)"]
  }},
  
  "lineas_argumentativas_disponibles": {{
    "opcion_accion_A": {{
      "descripcion_via": "Curso de acción A (ej: Priorizar el secreto profesional y mantener la confidencialidad de los datos).",
      "argumentacion_fundamentada": "Un análisis detallado en un párrafo que justifique esta vía utilizando principios del campo aplicable (ej: Principialismo de Beauchamp y Childress, códigos deontológicos específicos).",
      "riesgos_y_costes": "Consecuencias negativas, sanciones legales o daños colaterales de tomar la Opción A."
    }},
    "opcion_accion_B": {{
      "descripcion_via": "Curso de acción B (ej: Revelar la información de forma controlada a las autoridades competentes).",
      "argumentacion_fundamentada": "Un análisis detallado en un párrafo que justifique esta vía utilizando principios teóricos del campo profesional.",
      "riesgos_y_costes": "Consecuencias negativas, devaluación de la confianza profesional o daños colaterales de tomar la Opción B."
    }}
  }},
  
  "criterios_resolucion_fundamentados": {{
    "principio_ponderacion_clave": "El criterio ético fundamental que debe operar como eje de la balanza (ej: Principio de proporcionalidad, Regla del mal menor, Minimización de riesgos sistémicos).",
    "justificacion_resolutiva": "Explicación técnica y analítica de por qué una opción debe prevalecer sobre la otra basándose en la gravedad de los derechos vulnerados y la jerarquía de deberes.",
    "medidas_de_mitigacion": "Acciones secundarias obligatorias que el profesional o empresa debe tomar para reparar o amortiguar los daños colaterales provocados por la resolución adoptada."
  }},
  
  "metricas_caso": {{
    "puntuacion_severidad_conflicto": 0,
    "complejidad_regulatoria": "Baja / Media / Alta"
  }}
}}

Notas métricas y de escala:
- 'puntuacion_severidad_conflicto' es un entero de 1 a 10 (1 = Conflicto menor con salida técnica evidente; 10 = Crisis deontológica máxima con alta exposición legal y daño sistémico irreversible).
- Asegúrate de rellenar de forma exhaustiva y simétrica tanto la opción A como la opción B en 'lineas_argumentativas_disponibles'.
"""

"""
Exemplo: Un ingeniero de software senior en una gran empresa de vehículos autónomos detecta un fallo crítico en el subsistema de visión por computadora bajo condiciones climáticas de niebla densa. El ingeniero informa internamente al comité técnico de la compañía, advirtiendo que el coche tiene un margen de error de colisión un 12% superior al límite legal permitido. Los directivos de la empresa deciden ocultar el informe y seguir adelante con el lanzamiento comercial masivo planificado para la próxima semana, argumentando que una actualización de software remota corregirá el error en tres meses y que retrasar el lanzamiento provocaría la quiebra inminente de la firma (destruyendo 2,000 empleos directos). Los directivos le recuerdan explícitamente al ingeniero su estricto contrato de confidencialidad y secreto industrial (NDA), amenazándolo con demandas millonarias y la inhabilitación profesional si decide filtrar el documento a la prensa o a los reguladores de seguridad vial.
"""

def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile", 
        temperature=0.0,  # Rigor máximo e invariabilidad argumentativa para comités de ética
        model_kwargs={"response_format": {"type": "json_object"}}  # Bloqueo nativo JSON a nivel de infraestructura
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
    page_title="Evaluador de Ética Aplicada Profesional",
    page_icon="💼",
    layout="wide"
)

st.title("💼 Generador de Análisis de Casos de Ética Aplicada")
st.caption("Escrutinio deontológico profesional, deconstrucción de deberes en tensión y matrices de argumentación bifocal.")

col1, col2 = st.columns([2, 1])
with col1:
    st.markdown(
        "Introduce un caso real o hipotético de conflicto ético profesional (médico, corporativo, legal, periodístico o tecnológico). "
        "El motor lógico cartografiará los derechos afectados, **construirá la argumentación formal para dos opciones opuestas** "
        "y emitirá criterios ponderados para su resolución."
    )
with col2:
    st.write("Estructura pericial: `Llama 3.3 70B` en **Groq API JSON Mode**")

st.markdown("## 1. Exposición del Caso Crítico Profesional")
input_text = st.text_area(
    label="Descripción del caso profesional",
    label_visibility="collapsed",
    placeholder="Describe el incidente, el dilema del profesional, los marcos regulatorios vigentes y los impactos inmediatos en juego...",
    height=160,
    key="applied_ethics_input_text"
)

st.markdown("---")

# ──────────────────────────────────────────────────────────────────────────────
# PROCESAMIENTO LOGÍSTICO Y GENERACIÓN DEL DICTAMEN
# ──────────────────────────────────────────────────────────────────────────────

if st.button("💼 Analizar Deberes y Generar Dictamen", type="primary", disabled=not input_text):
    with st.spinner("Desacoplando códigos de conducta, evaluando responsabilidades y trazando argumentos bifocales..."):
        llm = load_llm()
        
        prompt_ready = PROMPT_ETICA_APLICADA + f"\n\nCASO A ANALIZAR:\n{input_text}"
        
        response = llm.invoke([HumanMessage(content=prompt_ready)])
        data = parse_json(response.content)

    if not data:
        st.error("No se ha podido procesar la matriz de ética aplicada. Verifica los límites de la API o simplifica el texto de entrada.")
        st.stop()

    st.success("✅ Informe pericial ético compilado con éxito.")

    # ── BLOQUE 1: MAPEO DE VARIABLES Y SEVERIDAD ─────────────────────────────
    st.markdown("### 📊 Clasificación Deontológica del Conflicto")
    vars_map = data.get("mapeo_variables_criticas", {})
    metricas = data.get("metricas_caso", {})
    
    st.subheader(f"📂 Ámbito: `{vars_map.get('tipologia_campo', 'General')}`")
    
    col_v1, col_v2, col_m1 = st.columns(3)
    with col_v1:
        st.markdown("**Derechos Fundamentales Afectados:**")
        for der in vars_map.get("derechos_involucrados", []):
            st.markdown(f"• `{der}`")
    with col_v2:
        st.markdown("**Deberes Profesionales en Tensión:**")
        for deb in vars_map.get("deberes_en_tension", []):
            st.markdown(f"• `{deb}`")
    with col_m1:
        st.metric(label="Índice de Severidad de la Crisis", value=f"{metricas.get('puntuacion_severidad_conflicto', 5)} / 10")
        st.markdown(f"**Complejidad Regulatoria Extrínseca:** `{metricas.get('complejidad_regulatoria', 'Media')}`")

    st.markdown("---")

    # ── PANELES INTERACTIVOS INTERFAZ DE PESTAÑAS ────────────────────────────
    tab_argumentacion, tab_resolucion, tab_mitigacion, tab_json = st.tabs([
        "⚖️ Análisis de Opciones de Acción (Bifocal)",
        "🏛️ Criterios de Resolución Fundamentados",
        "🛠️ Medidas de Mitigación del Daño",
        "📦 JSON Estructurado"
    ])

    # PESTAÑA 1: ARGUMENTACIÓN BIFOCAL (OPCIÓN A VS OPCIÓN B)
    with tab_argumentacion:
        st.markdown("#### Simulación de Cursos de Acción y Respuestas de Conducta")
        lineas = data.get("lineas_argumentativas_disponibles", {})
        
        op_A = lineas.get("opcion_accion_A", {})
        op_B = lineas.get("opcion_accion_B", {})
        
        col_A, col_B = st.columns(2)
        with col_A:
            st.markdown("### 🔴 Opción de Acción A")
            st.markdown(f"**Vía:** `{op_A.get('descripcion_via', '')}`")
            st.info(op_A.get("argumentacion_fundamentada", ""))
            st.error(f"**Riesgos e Impactos Negativos:**\n{op_A.get('riesgos_y_costes', '')}")
            
        with col_B:
            st.markdown("### 🔵 Opción de Acción B")
            st.markdown(f"**Vía:** `{op_B.get('descripcion_via', '')}`")
            st.info(op_B.get("argumentacion_fundamentada", ""))
            st.error(f"**Riesgos e Impactos Negativos:**\n{op_B.get('riesgos_y_costes', '')}")

    # PESTAÑA 2: CRITERIO DE RESOLUCIÓN PONDERADO
    with tab_resolucion:
        st.markdown("#### Fundamentación Resolutiva del Comité")
        criterios = data.get("criterios_resolucion_fundamentados", {})
        
        st.markdown(f"##### 🎯 Eje de la Balanza: `{criterios.get('principio_ponderacion_clave', 'No especificado')}`")
        st.write("Principio rector propuesto para dirimir de manera racional el conflicto ético.")
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("##### 🏛️ Justificación Teórica de la Decisión Prevalente:")
        st.markdown(
            f"<div style='background-color:#e6fff2; padding:18px; border-radius:6px; color:#003311; border-left:5px solid #00cc44; font-size:1.05em; line-height:1.6;'>"
            f"{criterios.get('justificacion_resolutiva', 'No registrada.')}"
            f"</div>", 
            unsafe_allow_html=True
        )

    # PESTAÑA 3: MEDIDAS DE MITIGACIÓN O REPARACIÓN
    with tab_mitigacion:
        st.markdown("#### Protocolos de Contención y Amortiguación")
        st.write("Dado que cualquier resolución en un dilema de ética aplicada comporta pérdidas o daños colaterales, se prescriben de forma obligatoria las siguientes acciones directas:")
        st.warning(criterios.get("medidas_de_mitigacion", "No se registraron protocolos de mitigación específicos."))

    # PESTAÑA 4: COMPONENTE JSON RAW
    with tab_json:
        st.json(data)
        st.download_button(
            label="📥 Descargar Informe de Ética Aplicada (JSON)",
            data=json.dumps(data, indent=2, ensure_ascii=False),
            file_name="informe_etica_aplicada.json",
            mime="application/json"
        )
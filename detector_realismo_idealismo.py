import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
import json
import os
from dotenv import load_dotenv, find_dotenv

# Cargar variables de entorno
_ = load_dotenv(find_dotenv())

# ──────────────────────────────────────────────────────────────────────────────
# PROMPT: CLASIFICADOR MULTIDOMINIO EN EL ESPECTRO REALISMO-IDEALISMO
# ──────────────────────────────────────────────────────────────────────────────

PROMPT_REALISMO_IDEALISMO = """
Eres un epistemólogo analítico de nivel postdoctoral y especialista en la disputa metafísica contemporánea entre el Realismo y el Idealismo (así como sus vertientes anti-realistas, constructivistas e instrumentalistas). Tu tarea es auditar fragmentos filosóficos para trazar el perfil ontológico exacto del autor.

Debes deconstruir las afirmaciones del texto provisto y empaquetar tu veredicto en un objeto JSON válido.

INSTRUCCIÓN CRÍTICA DE ESTRUCTURA:
Responde ÚNICAMENTE con un objeto JSON válido.
No incluyas textos introductorios, preámbulos ni bloques de marcado markdown fuera del propio JSON.

Estructura obligatoria del JSON:
{{
  "sinopsis_epistemica": "Breve resumen de la orientación general del autor respecto al acceso cognitivo a la realidad.",
  "perfil_numerico_espectro": {{
    "realismo_metafisico": 0,
    "realismo_cientifico": 0,
    "realismo_moral": 0,
    "realismo_matematico": 0
  }},
  "desglose_por_dominios": {{
    "dominio_metafisico": {{
      "clasificacion": "Realismo Directo / Idealismo Trascendental / Solipsismo / Fenomenalismo / Realismo Crítico / Constructivismo",
      "argumentos_aislados": "Premisas clave que usa el autor para sostener o negar la independencia de la realidad externa respecto a la mente.",
      "comparacion_estandar": "Cómo se alinea esta visión con autores clásicos o contemporáneos (ej: Kant, Berkeley, Searle, Putnam)."
    }},
    "dominio_cientifico": {{
      "clasificacion": "Realismo Científico / Instrumentalismo / Empirismo Constructivo / Anti-realismo",
      "argumentos_aislados": "Premisas sobre el estatus ontológico de las entidades inobservables de la ciencia (ej: electrones, campos).",
      "comparacion_estandar": "Relación con el debate contemporáneo (ej: Boyd, Psillos, van Fraassen)."
    }},
    "dominio_moral": {{
      "clasificacion": "Realismo Moral / Expresivismo / Teoría del Error / Constructivismo Moral / Relativismo",
      "argumentos_aislados": "Premisas sobre si los hechos morales son objetivos o proyecciones de la mente humana.",
      "comparacion_estandar": "Relación con el debate metaético (ej: Mackie, Moore, Korsgaard)."
    }},
    "dominio_matematico": {{
      "clasificacion": "Platonismo Matemático / Nominalismo / Ficcionalismo / Intuicionismo",
      "argumentos_aislados": "Premisas sobre el modo de existencia de los objetos matemáticos (números, conjuntos).",
      "comparacion_estandar": "Relación con la filosofía de la matemática (ej: Quine, Gödel, Field, Brouwer)."
    }}
  }},
  "diagnostico_perfil_ontologico": "Un diagnóstico integrador final de 3 o 4 frases que defina si el autor posee una ontología híbrida (ej: realista científico pero anti-realista moral) o si es sistemáticamente homogéneo, evaluando su solidez epistémica general."
}}

Notas métricas y de escala:
- Los valores dentro de 'perfil_numerico_espectro' deben ser estrictamente números enteros del -5 al +5.
  * -5 = Idealismo Radical / Anti-realismo Absoluto / Ficcionalismo (La realidad depende enteramente del sujeto/lenguaje).
  * 0 = Postura agnóstica / Neutral / Instrumentalismo puro.
  * +5 = Realismo Robusto / Platonismo / Objetivismo radical (Existencia totalmente independiente y objetiva).
- Si el texto no menciona explícitamente un dominio (por ejemplo, matemáticas), infiere la puntuación latente basada en sus presuposiciones epistemológicas generales en el texto o marca 0 justificándolo en los argumentos.
"""

def load_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.0,  # Cero absoluto para un diagnóstico taxonómico riguroso e invariable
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
    page_title="Detector Realismo e Idealismo",
    page_icon="⚖️",
    layout="wide"
)

st.title("⚖️ Detector de Realismo e Idealismo en Textos Filosóficos")
st.caption("Mapeo multidominio en los ejes de la objetividad metafísica, metaética, matemática y de la filosofía de la ciencia.")

col1, col2 = st.columns([2, 1])
with col1:
    st.markdown(
        "Introduce un ensayo, párrafo o tratado filosófico. El motor inferencial examinará "
        "las premisas ontológicas implícitas del autor y graficará su posición en el "
        "espectro **Realismo vs. Idealismo/Anti-realismo** a través de cuatro dimensiones fundamentales."
    )
with col2:
    st.write("Infraestructura epistémica: `Llama 3.3 70B` en **Groq JSON-Mode**")

st.markdown("## 1. Cuerpo del Texto Filosófico a Analizar")
input_text = st.text_area(
    label="Texto filosófico a evaluar",
    label_visibility="collapsed",
    placeholder="Pega aquí el fragmento del autor (Kant, Berkeley, Locke, Putnam, Mackie o tus propios textos) para detectar su huella ontológica...",
    height=140,
    key="realism_input_text"
)

st.markdown("---")

"""Ejemplo: Las leyes de la física y las partículas subatómicas, como los quarks y los electrones, poseen una existencia objetiva e independiente de nuestros marcos conceptuales; están ahí fuera y la ciencia las descubre. Sin embargo, no ocurre lo mismo con las matemáticas ni con la moral. Los números y los conjuntos son meras ficciones útiles, herramientas gramaticales inventadas por la mente humana para ordenar la experiencia. Del mismo modo, los valores éticos como la justicia o la maldad no son propiedades reales del tejido del cosmos, sino proyecciones puramente subjetivas y emocionales que nuestra conciencia arroja sobre un universo físico que, en última instancia, es completamente ciego y carente de significado intrínseco."""
"""Ejemplo 2: El mundo físico y material que percibimos no es más que una proyección fenoménica, un tejido de apariencias cuya existencia depende constitutivamente de las estructuras a priori de nuestra propia conciencia. Lo que la ciencia llama partículas subatómicas o campos de fuerza no son entidades independientes 'ahí fuera', sino modelos matemáticos e instrumentalistas útiles creados por la mente para ordenar el flujo de la experiencia. La verdadera realidad pertenece a las verdades eternas de la geometría y la lógica, las cuales poseen un ser absoluto y objetivo, independiente del ser humano. Asimismo, el Bien y las leyes de la moralidad no son meras emociones subjetivas, sino formas puras e inteligibles que guían el orden racional del cosmos y que existen con total independencia de las contingencias materiales."""

# ──────────────────────────────────────────────────────────────────────────────
# PROCESAMIENTO Y GENERACIÓN DEL DIAGNÓSTICO
# ──────────────────────────────────────────────────────────────────────────────

if st.button("⚖️ Trazar Perfil Ontológico", type="primary", disabled=not input_text):
    with st.spinner("Aislando compromisos epistémicos, midiendo coeficientes de objetividad y contrastando con el canon analítico..."):
        llm = load_llm()
        
        prompt_ready = PROMPT_REALISMO_IDEALISMO + f"\n\nTEXTO FILOSÓFICO A AUDITAR:\n{input_text}"
        
        response = llm.invoke([HumanMessage(content=prompt_ready)])
        data = parse_json(response.content)

    if not data:
        st.error("Error crítico: El motor metalógico no pudo estructurar el perfil en un JSON válido. Verifique la naturaleza de la entrada.")
        st.stop()

    st.success("✅ Cartografía ontológica generada con éxito.")

    # ── BLOQUE 1: GRÁFICO DINÁMICO DEL ESPECTRO ONTOLÓGICO ──────────────────
    st.markdown("### 📊 Gráfica de Posicionamiento Ontológico")
    st.caption(f"*Sinopsis epistémica:* {data.get('sinopsis_epistemica', '')}")
    
    perfil = data.get("perfil_numerico_espectro", {})
    
    # Renderizar barras visuales interactivas imitando un gráfico de espectro
    dominios_nombres = {
        "realismo_metafisico": "🌌 Realismo Metafísico (Mundo Externo)",
        "realismo_cientifico": "🔬 Realismo Científico (Inobservables)",
        "realismo_moral": "⚖️ Realismo Moral (Valores/Hechos Éticos)",
        "realismo_matematico": "📐 Realismo Matemático (Platonismo)"
    }
    
    col_bars, col_diag = st.columns([1, 1])
    
    with col_bars:
        st.write("**Desplazamiento en el eje (Idealismo [-5] a Realismo [+5]):**")
        for key, label in dominios_nombres.items():
            val = perfil.get(key, 0)
            # Normalizar para visualización de barra en streamlit (de -5/5 a 0/100%)
            progress_val = (val + 5) / 10.0
            
            # Formatear el color o etiqueta de la métrica
            tipo_postura = "Realista" if val > 0 else ("Idealista/Anti-realista" if val < 0 else "Neutral/Instrumental")
            
            st.write(f"**{label}**: `{val}` ({tipo_postura})")
            st.progress(float(progress_val))
            
    with col_diag:
        st.markdown("**Diagnóstico de Coherencia Sistemática:**")
        st.info(data.get("diagnostico_perfil_ontologico", ""))

    st.markdown("---")

    # ── PANELES INTERACTIVOS INTERFAZ DE PESTAÑAS ────────────────────────────
    tab_meta, tab_ciencia, tab_moral, tab_mate, tab_json = st.tabs([
        "🌌 Metafísica",
        "🔬 Ciencia",
        "⚖️ Metaética",
        "📐 Matemáticas",
        "📦 JSON Raw"
    ])
    
    desglose = data.get("desglose_por_dominios", {})

    # DOMINIO 1: METAFÍSICA
    with tab_meta:
        dm = desglose.get("dominio_metafisico", {})
        st.markdown(f"#### Categoría: `{dm.get('clasificacion', 'No determinada')}`")
        st.markdown("**Argumentos aislados en el texto:**")
        st.write(dm.get("argumentos_aislados", ""))
        st.markdown("##### 🏛️ Contraste con el Canon Filosófico:")
        st.warning(dm.get("comparacion_estandar", ""))

    # DOMINIO 2: CIENCIA
    with tab_ciencia:
        dc = desglose.get("dominio_cientifico", {})
        st.markdown(f"#### Categoría: `{dc.get('clasificacion', 'No determinada')}`")
        st.markdown("**Argumentos aislados en el texto:**")
        st.write(dc.get("argumentos_aislados", ""))
        st.markdown("##### 🏛️ Contraste con el Canon Filosófico:")
        st.warning(dc.get("comparacion_estandar", ""))

    # DOMINIO 3: MORAL
    with tab_moral:
        dmo = desglose.get("dominio_moral", {})
        st.markdown(f"#### Categoría: `{dmo.get('clasificacion', 'No determinada')}`")
        st.markdown("**Argumentos aislados en el texto:**")
        st.write(dmo.get("argumentos_aislados", ""))
        st.markdown("##### 🏛️ Contraste con el Canon Filosófico:")
        st.warning(dmo.get("comparacion_estandar", ""))

    # DOMINIO 4: MATEMÁTICAS
    with tab_mate:
        dma = desglose.get("dominio_matematico", {})
        st.markdown(f"#### Categoría: `{dma.get('clasificacion', 'No determinada')}`")
        st.markdown("**Argumentos aislados en el texto:**")
        st.write(dma.get("argumentos_aislados", ""))
        st.markdown("##### 🏛️ Contraste con el Canon Filosófico:")
        st.warning(dma.get("comparacion_estandar", ""))

    # DOMINIO 5: JSON RAW DATA
    with tab_json:
        st.json(data)
        st.download_button(
            label="📥 Descargar Perfil Epistémico (JSON)",
            data=json.dumps(data, indent=2, ensure_ascii=False),
            file_name="perfil_realismo_idealismo.json",
            mime="application/json"
        )
"""
Visor 3D Responsivo + VR · Streamlit
Diseño: Ing. Hernan Quiroz
"""

import base64
import streamlit as st
import streamlit.components.v1 as components
from viewer import get_viewer_html, CREDIT

# ---------- Configuración de página ----------
st.set_page_config(
    page_title="Visor 3D · Hernan Quiroz",
    page_icon="🥽",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- CSS global ----------
st.markdown("""
    <style>
        .main .block-container { padding-top: 0.5rem !important; padding-bottom: 0 !important; max-width: 100% !important; }
        header[data-testid="stHeader"] { background: transparent; }
        .stApp { background: #0a0a1a; }
        section[data-testid="stSidebar"] {
            background: #12121f;
            border-right: 1px solid rgba(0,212,255,0.15);
        }
        .credit-badge {
            display: inline-block;
            padding: 6px 14px;
            border-radius: 999px;
            background: rgba(0,212,255,0.1);
            border: 1px solid rgba(0,212,255,0.4);
            color: #00d4ff;
            font-weight: 600;
            font-size: 13px;
            margin-top: 8px;
        }
    </style>
""", unsafe_allow_html=True)

# ---------- Sidebar ----------
with st.sidebar:
    st.markdown("## 🥽 Visor 3D")
    st.markdown(f"<div class='credit-badge'>{CREDIT}</div>", unsafe_allow_html=True)
    st.markdown("---")

    st.markdown("### 📦 Cargar modelo")
    uploaded = st.file_uploader(
        "Sube tu archivo `.glb` exportado de Tinkercad",
        type=["glb"],
        help="En Tinkercad: Exportar → 3D → GLTF (.glb)",
    )

    st.markdown("---")
    st.markdown("### 🎛️ Controles")
    st.markdown("""
    - **Móvil/Tablet**: 1 dedo rota · 2 dedos zoom/pan
    - **PC**: Ratón + rueda
    - **TV**: Flechas del mando + Enter
    - **VR**: Botón *Enter VR* (gafas compatibles WebXR)
    """)

    st.markdown("---")
    st.markdown("### 🔗 Enlaces")
    st.markdown("- [GitHub](https://github.com/)")
    st.markdown("- [Streamlit](https://streamlit.io)")

# ---------- Contenido principal ----------
if uploaded is not None:
    try:
        model_base64 = base64.b64encode(uploaded.read()).decode("utf-8")
        html = get_viewer_html(model_base64=model_base64)
        st.success(f"✅ Modelo cargado: **{uploaded.name}**")
    except Exception as e:
        st.error(f"❌ Error leyendo el archivo: {e}")
        html = get_viewer_html()
else:
    html = get_viewer_html(
        model_url="https://threejs.org/examples/models/gltf/DamagedHelmet/glTF/DamagedHelmet.gltf"
    )
    st.info("💡 Carga tu propio `.glb` desde la barra lateral. Mientras tanto, se muestra un modelo de ejemplo.")

# ---------- Render del visor ----------
components.html(html, height=900, scrolling=False)

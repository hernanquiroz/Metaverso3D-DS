"""
Visor 3D Interactivo + VR · Streamlit
Diseño: Ing. Hernan Quiroz
"""

import base64
import streamlit as st
import streamlit.components.v1 as components
from viewer import get_viewer_html, CREDIT, ENVIRONMENTS

# ---------- Configuración de página ----------
st.set_page_config(
    page_title="Visor 3D Interactivo · Hernan Quiroz",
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
        .feature-list {
            background: rgba(0,212,255,0.05);
            border-left: 3px solid #00d4ff;
            padding: 10px 14px;
            border-radius: 6px;
            font-size: 13px;
            margin: 8px 0;
        }
    </style>
""", unsafe_allow_html=True)

# ---------- Sidebar ----------
with st.sidebar:
    st.markdown("## 🥽 Visor 3D")
    st.markdown(f"<div class='credit-badge'>{CREDIT}</div>", unsafe_allow_html=True)
    st.markdown("---")

    # ----- Selector de ambiente -----
    st.markdown("### 🌅 Ambiente HDRI")
    env_keys = list(ENVIRONMENTS.keys())
    env_labels = [ENVIRONMENTS[k]["name"] for k in env_keys]
    selected_label = st.selectbox(
        "Selecciona el ambiente",
        env_labels,
        index=0,
        help="Cambia iluminación, suelo y atmósfera. HDRIs CC0 de Poly Haven."
    )
    selected_env = env_keys[env_labels.index(selected_label)]

    st.markdown("---")

    # ----- Carga de modelo -----
    st.markdown("### 📦 Cargar modelo")
    uploaded = st.file_uploader(
        "Sube tu archivo `.glb` exportado de Tinkercad",
        type=["glb"],
        help="En Tinkercad: Exportar → 3D → GLTF (.glb)"
    )

    st.markdown("---")

    # ----- Guía de interacción -----
    st.markdown("### 🎮 Cómo interactuar")
    st.markdown("""
    <div class='feature-list'>
    <b>🖱️ Mouse (PC):</b><br>
    · Clic en objeto → seleccionar<br>
    · G / R / S → mover / rotar / escalar<br>
    · Esc → soltar
    </div>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div class='feature-list'>
    <b>📱 Touch (móvil/tablet):</b><br>
    · Tocar objeto → seleccionar<br>
    · Arrastrar gizmo de colores<br>
    · Tocar vacío → soltar
    </div>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div class='feature-list'>
    <b>🎮 VR (controladores):</b><br>
    · Apuntar con rayo<br>
    · Gatillo → agarrar<br>
    · Soltar gatillo → liberar
    </div>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div class='feature-list'>
    <b>🤚 VR (manos):</b><br>
    · Pinch (pellizco) → agarrar<br>
    · Abrir mano → liberar
    </div>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div class='feature-list'>
    <b>📺 TV (mando):</b><br>
    · Flechas → rotar cámara<br>
    · Enter → rotar objeto<br>
    · Volver atrás
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # ----- Estado de efectos -----
    st.markdown("### ✨ Efectos activos")
    st.markdown("""
    - 💡 Iluminación HDRI (IBL)
    - 🌑 Sombras PCF suaves
    - 🪞 Suelo reflectante PBR
    - 🌫️ Niebla volumétrica
    - 🎨 Tone mapping ACES
    - 🔵 Rim light azul
    - 🎯 Gizmo interactivo 3D
    """)

    st.markdown("---")
    st.markdown("### 🔗 Enlaces")
    st.markdown("- [Three.js](https://threejs.org)")
    st.markdown("- [WebXR](https://immersiveweb.dev)")
    st.markdown("- [Poly Haven (HDRIs CC0)](https://polyhaven.com/hdris)")

# ---------- Contenido principal ----------
if uploaded is not None:
    try:
        model_base64 = base64.b64encode(uploaded.read()).decode("utf-8")
        html = get_viewer_html(model_base64=model_base64, environment=selected_env)
        st.success(f"✅ Modelo: **{uploaded.name}** · Ambiente: **{selected_label}**")
    except Exception as e:
        st.error(f"❌ Error leyendo el archivo: {e}")
        html = get_viewer_html(environment=selected_env)
else:
    html = get_viewer_html(
        model_url="https://threejs.org/examples/models/gltf/DamagedHelmet/glTF/DamagedHelmet.gltf",
        environment=selected_env
    )
    st.info(f"💡 Sube tu `.glb` desde la barra lateral. Ambiente: **{selected_label}**")

# ---------- Render del visor ----------
components.html(html, height=900, scrolling=False)

# 🥽 Visor 3D Responsivo + VR

**Diseño: Ing. Hernan Quiroz**

Visor 3D universal para ver modelos de Tinkercad (`.glb`) desde cualquier ángulo,
en móvil, tablet, PC, TV y gafas VR (WebXR). Desplegado sobre Streamlit + GitHub.

## 🚀 Demo

- **Streamlit Cloud**: `https://<tu-usuario>.streamlit.app`
- **GitHub Pages** (opcional, estático): `https://<tu-usuario>.github.io/<repo>/`

## ✨ Características

- ✅ Carga modelos `.glb` exportados de Tinkercad
- ✅ Rotación libre 360° (arriba, abajo, laterales, detalle)
- ✅ Responsive: móvil, tablet, PC, TV de cualquier tamaño
- ✅ Modo VR (WebXR) con botón "Enter VR" y controladores 3D
- ✅ Controles táctiles, ratón y mando a distancia
- ✅ Rendimiento adaptativo (detecta móvil/TV y ajusta calidad)

## 📦 Instalación local

```bash
pip install -r requirements.txt
streamlit run app.py

# 🥽 Visor 3D Interactivo + VR

**Diseño: Ing. Hernan Quiroz**

Visor 3D universal con ambiente HDRI realista, sombras suaves, niebla volumétrica,
suelo reflectante y manipulación total de objetos con **mouse, touch, controles VR
y seguimiento de manos**. Funciona en móvil, tablet, PC, TV y gafas VR (WebXR).

## 🚀 Demo

- **Streamlit Cloud**: `https://<tu-usuario>.streamlit.app`

## ✨ Características

### Visualización
- ✅ Carga modelos `.glb` exportados de Tinkercad
- ✅ Iluminación HDRI (IBL) con 3 ambientes CC0 intercambiables
- ✅ Sombras suaves PCF
- ✅ Suelo reflectante PBR
- ✅ Niebla volumétrica
- ✅ Tone mapping ACES cinematográfico
- ✅ Responsive: móvil, tablet, PC, TV de cualquier tamaño

### Interacción (¡lo nuevo!)
- 🖱️ **Mouse**: clic para seleccionar · arrastra el gizmo · teclas `G`/`R`/`S` para mover/rotar/escalar · `Esc` para soltar
- 📱 **Touch**: toca el objeto · arrastra el gizmo con el dedo
- 🎮 **VR (controladores)**: apunta con el rayo · **gatillo** para agarrar · suelta para liberar
- 🤚 **VR (manos)**: muestra tus manos · **pinch** (pellizco) para agarrar
- 📺 **TV**: flechas del mando para rotar cámara · `Enter` para rotar el objeto

### Realidad Virtual (WebXR)
- 🥽 Botón **Enter VR** con sesión inmersiva
- 🎮 Modelos visuales de controladores Quest/Pico
- 🤚 Seguimiento de manos si el visor lo soporta
- 🎯 Rayos visuales para apuntar
- 🌐 Funciona con **cualquier visor WebXR** (Quest, Pico, Index, etc.)

## 📦 Instalación local

```bash
pip install -r requirements.txt
streamlit run app.py

"""
Visor 3D WebXR responsivo - Módulo de renderizado.
Diseño: Ing. Hernan Quiroz
"""

import json

CREDIT = "Diseño: Ing. Hernan Quiroz"

VIEWER_TEMPLATE = r"""
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>Visor 3D · Hernan Quiroz</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        html, body { width: 100%; height: 100%; overflow: hidden; background: #0a0a1a;
                     font-family: system-ui, -apple-system, "Segoe UI", sans-serif; }
        #canvas-container { width: 100%; height: 100%; position: absolute; inset: 0; }
        #info, #credit, #loading {
            position: absolute; color: #fff; background: rgba(0,0,0,0.55);
            padding: 8px 14px; border-radius: 8px; font-size: 13px;
            backdrop-filter: blur(8px); -webkit-backdrop-filter: blur(8px);
            z-index: 10; pointer-events: none; user-select: none;
        }
        #info    { top: 12px; left: 12px; max-width: calc(100% - 24px); }
        #credit  { bottom: 12px; right: 12px; font-weight: 600;
                   border: 1px solid rgba(0,212,255,0.35); color: #00d4ff; }
        #loading { top: 50%; left: 50%; transform: translate(-50%,-50%);
                   font-size: 15px; text-align: center; }
        #vr-button-container {
            position: absolute; bottom: 60px; left: 50%; transform: translateX(-50%);
            z-index: 20; pointer-events: auto;
        }
        #vr-button-container button {
            background: rgba(0,212,255,0.15) !important;
            border: 1px solid #00d4ff !important;
            color: #00d4ff !important;
            padding: 10px 22px !important;
            border-radius: 999px !important;
            font-size: 14px !important;
            font-weight: 600 !important;
            cursor: pointer !important;
            backdrop-filter: blur(6px);
            transition: all 0.2s ease;
        }
        #vr-button-container button:hover {
            background: rgba(0,212,255,0.3) !important;
            transform: translateY(-1px);
        }
        @media (max-width: 768px) {
            #info, #credit, #loading { font-size: 11px; padding: 6px 10px; }
            #vr-button-container { bottom: 50px; }
        }
        @media (min-width: 1920px) {
            #info, #credit { font-size: 16px; padding: 10px 18px; }
        }
    </style>
</head>
<body>
    <div id="canvas-container"></div>
    <div id="info">🖱️ Arrastra · Rueda/pinza zoom · Click derecho/dos dedos mover</div>
    <div id="loading">⏳ Cargando modelo…</div>
    <div id="credit">__CREDIT__</div>
    <div id="vr-button-container"></div>

    <script type="importmap">
    {
        "imports": {
            "three": "https://unpkg.com/three@0.160.0/build/three.module.js",
            "three/addons/": "https://unpkg.com/three@0.160.0/examples/jsm/"
        }
    }
    </script>

    <script type="module">
    import * as THREE from 'three';
    import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
    import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
    import { VRButton } from 'three/addons/webxr/VRButton.js';
    import { XRControllerModelFactory } from 'three/addons/webxr/XRControllerModelFactory.js';

    // ---------- Detección de dispositivo ----------
    const UA = navigator.userAgent;
    const isMobile = /Android|iPhone|iPad|iPod/i.test(UA);
    const isTV = /SmartTV|TV|FireTV|Android TV|CrKey/i.test(UA) || window.screen.width >= 1920;

    // ---------- Escena ----------
    const scene = new THREE.Scene();
    scene.background = new THREE.Color(0x0a0a1a);

    const camera = new THREE.PerspectiveCamera(45, window.innerWidth / window.innerHeight, 0.01, 1000);
    camera.position.set(2, 1.5, 3);

    const renderer = new THREE.WebGLRenderer({
        antialias: !isTV,
        powerPreference: isMobile ? "default" : "high-performance"
    });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, isTV ? 1.5 : 2));
    renderer.setSize(window.innerWidth, window.innerHeight);
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    renderer.xr.enabled = true;
    document.getElementById('canvas-container').appendChild(renderer.domElement);

    // ---------- Controles ----------
    const controls = new OrbitControls(camera, renderer.domElement);
    controls.enableDamping = true;
    controls.dampingFactor = 0.05;
    controls.minPolarAngle = 0;
    controls.maxPolarAngle = Math.PI;
    controls.enableZoom = true;
    controls.zoomSpeed = 1.2;
    controls.enablePan = true;
    controls.touches = { ONE: THREE.TOUCH.ROTATE, TWO: THREE.TOUCH.DOLLY_PAN };

    // ---------- Luces ----------
    scene.add(new THREE.AmbientLight(0xffffff, 0.6));
    const key = new THREE.DirectionalLight(0xffffff, 1.6);
    key.position.set(5, 10, 7);
    scene.add(key);
    const fill = new THREE.DirectionalLight(0xffffff, 0.5);
    fill.position.set(-5, -5, -5);
    scene.add(fill);
    const rim = new THREE.DirectionalLight(0x00d4ff, 0.4);
    rim.position.set(0, 5, -10);
    scene.add(rim);

    // ---------- Botón VR ----------
    const vrButton = VRButton.createButton(renderer);
    vrButton.style.position = 'relative';
    vrButton.style.bottom = 'auto';
    vrButton.style.left = 'auto';
    document.getElementById('vr-button-container').appendChild(vrButton);

    // ---------- Controladores VR ----------
    const controllerModelFactory = new XRControllerModelFactory();
    for (let i = 0; i < 2; i++) {
        const ctrl = renderer.xr.getController(i);
        ctrl.addEventListener('selectstart', () => {
            // Interacción: rotar el modelo al presionar gatillo
            if (model) model.rotation.y += Math.PI / 8;
        });
        scene.add(ctrl);

        const grip = renderer.xr.getControllerGrip(i);
        grip.add(controllerModelFactory.createControllerModel(grip));
        scene.add(grip);
    }

    // ---------- Ajuste responsivo de cámara ----------
    const fit = { width: 3, height: 3 };
    function adjustCamera() {
        const aspect = window.innerWidth / window.innerHeight;
        camera.aspect = aspect;
        const tanHalfFov = Math.tan(THREE.MathUtils.degToRad(camera.fov) / 2);
        const distV = fit.height / 2 / tanHalfFov;
        const distH = fit.width  / 2 / (tanHalfFov * aspect);
        const dist  = Math.max(distV, distH) + 1.0;
        if (!renderer.xr.isPresenting) {
            const dir = camera.position.clone().normalize();
            camera.position.copy(dir.multiplyScalar(dist));
        }
        camera.updateProjectionMatrix();
        controls.update();
    }

    // ---------- Carga del modelo ----------
    const loader = new GLTFLoader();
    let model = null;
    const modelData = __MODEL_DATA__;

    function loadModel(data) {
        const onLoad = (gltf) => {
            model = gltf.scene;
            const box = new THREE.Box3().setFromObject(model);
            const size = box.getSize(new THREE.Vector3());
            const center = box.getCenter(new THREE.Vector3());
            const maxDim = Math.max(size.x, size.y, size.z);
            const scale = 2 / maxDim;
            model.scale.set(scale, scale, scale);
            const scaledBox = new THREE.Box3().setFromObject(model);
            const scaledCenter = scaledBox.getCenter(new THREE.Vector3());
            model.position.sub(scaledCenter);
            scene.add(model);
            controls.target.set(0, 0, 0);
            adjustCamera();
            document.getElementById('loading').style.display = 'none';
        };

        const onProgress = (xhr) => {
            if (xhr.total) {
                const pct = Math.round((xhr.loaded / xhr.total) * 100);
                document.getElementById('loading').textContent = `⏳ Cargando… ${pct}%`;
            }
        };

        const onError = (err) => {
            console.error('Error GLTF:', err);
            document.getElementById('loading').textContent = '❌ Error al cargar el modelo';
        };

        if (data.type === 'url') {
            loader.load(data.value, onLoad, onProgress, onError);
        } else if (data.type === 'base64') {
            try {
                const binary = atob(data.value);
                const bytes = new Uint8Array(binary.length);
                for (let i = 0; i < binary.length; i++) bytes[i] = binary.charCodeAt(i);
                loader.parse(bytes.buffer, '', onLoad, onError);
            } catch (e) { onError(e); }
        }
    }
    loadModel(modelData);

    // ---------- Resize ----------
    let resizeTimeout;
    window.addEventListener('resize', () => {
        clearTimeout(resizeTimeout);
        resizeTimeout = setTimeout(() => {
            renderer.setSize(window.innerWidth, window.innerHeight);
            adjustCamera();
        }, 100);
    });
    window.addEventListener('orientationchange', () => setTimeout(adjustCamera, 300));

    // ---------- Teclado para TV ----------
    window.addEventListener('keydown', (e) => {
        const step = 0.15;
        switch (e.key) {
            case 'ArrowLeft':  camera.position.applyAxisAngle(new THREE.Vector3(0,1,0), -step); break;
            case 'ArrowRight': camera.position.applyAxisAngle(new THREE.Vector3(0,1,0),  step); break;
            case 'ArrowUp':    camera.position.y += step; break;
            case 'ArrowDown':  camera.position.y -= step; break;
            case 'Enter':      if (model) model.rotation.y += Math.PI / 8; break;
            default: return;
        }
        camera.lookAt(controls.target);
        controls.update();
    });

    // ---------- Loop ----------
    renderer.setAnimationLoop(() => {
        controls.update();
        renderer.render(scene, camera);
    });

    // Ajuste inicial
    adjustCamera();
    </script>
</body>
</html>
"""


def get_viewer_html(model_url: str = None, model_base64: str = None) -> str:
    """
    Devuelve el HTML completo del visor.
    Prioriza model_base64 si está presente; si no, usa model_url.
    """
    if model_base64:
        model_data = {"type": "base64", "value": model_base64}
    elif model_url:
        model_data = {"type": "url", "value": model_url}
    else:
        # Modelo de ejemplo (Three.js oficial)
        model_data = {
            "type": "url",
            "value": "https://threejs.org/examples/models/gltf/DamagedHelmet/glTF/DamagedHelmet.gltf"
        }

    html = VIEWER_TEMPLATE.replace("__MODEL_DATA__", json.dumps(model_data))
    html = html.replace("__CREDIT__", CREDIT)
    return html

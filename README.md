# 🤖 t3_ml: Proyectos de Machine Learning con Python

Repositorio académico donde reúno distintos proyectos de **Machine Learning**, una **API con FastAPI**, una **página web con Django** y un **chatbot de Telegram**. 🚀

👩‍💻 **Autora:** María Paula Rivera
📚 **Formación:** Tecnólogo en Análisis y Desarrollo de Software

---

## 🌐 Despliegues en producción

| Servicio | Tecnología | URL |
|---|---|---|
| 🏠 Frontend del Tasador | Django (Railway) | https://t3ml-production-427f7cfb.up.railway.app/ |
| ⚙️ Backend (API) | FastAPI (Railway) | https://dependable-magic-production-7e0a3f39.up.railway.app/ |
| 👁️ Visión por Computador | Vercel | https://t3-ml-iota.vercel.app/ |
| 🌳 Predicción de enfermedad (Random Forest) | Streamlit | https://mapu0825-t3--ml-modelsrandom-forest3-predecir-enfermedad-crujc5.streamlit.app/ |

☁️ El frontend y el backend del tasador están desplegados en **Railway**, cada uno como un servicio separado apuntando a su propia carpeta del repositorio (Root Directory). El proyecto de visión por computador está desplegado en **Vercel** y la app de Random Forest en **Streamlit Community Cloud**.

> 💡 La documentación interactiva de la API (Swagger) está en: `https://dependable-magic-production-7e0a3f39.up.railway.app/docs`

---

## 🗂️ Estructura del proyecto

```
t3_ml/
├── 📁 data_load/
└── 📁 ml_models/
    ├── 📁 chatbot/                  🤖 Chatbot de Telegram
    │   └── bot.py
    ├── 📁 computer_vision/          👁️ Detección de rostros
    │   ├── main.ipynb
    │   ├── faces.webp
    │   └── haarcascade_frontalface_default.xml
    ├── 📁 linear_regression/        🏡 Tasador de viviendas
    │   ├── 📁 backend/              ⚙️ API con FastAPI
    │   │   ├── main.py
    │   │   ├── train.py
    │   │   ├── requirements.txt
    │   │   ├── Dockerfile
    │   │   └── model/linear_model.joblib
    │   └── 📁 frontend/             🖥️ Página web con Django
    │       ├── manage.py
    │       ├── config/
    │       └── tasador/
    │           └── templates/tasador/index.html
    └── 📁 random_forest/            🌳 Modelo Random Forest
```

---

## 🏡 1. Tasador de Viviendas (Regresión Lineal)

Calcula el **precio estimado de una vivienda** a partir de sus características usando un modelo de **regresión lineal**.

### 🔄 Cómo funciona

1. 🧠 `train.py` entrena el modelo con **scikit-learn** (`LinearRegression`) y lo guarda como `model/linear_model.joblib` usando **joblib**.
2. ⚙️ `main.py` (FastAPI) carga el modelo al iniciar y expone la API de predicción.
3. 🖥️ El frontend en Django muestra la página **"Tasador de Viviendas"** (`index.html`), que consume la API.
4. ☁️ Ambos se despliegan en Railway.

### ⚙️ Backend (FastAPI)

```bash
cd ml_models/linear_regression/backend

# 1️⃣ Entrenar y generar el modelo
python train.py

# 2️⃣ Levantar la API
uvicorn main:app --reload
```

- 🌍 API local: `http://127.0.0.1:8000`
- 📖 Documentación: `http://127.0.0.1:8000/docs`
- 🔐 **CORS** configurado con `CORSMiddleware` para permitir las peticiones del frontend.
- 🐳 Incluye `Dockerfile`, que escucha en el puerto que entrega Railway (`$PORT`).

### 🖥️ Frontend (Django)

```bash
cd ml_models/linear_regression/frontend
python manage.py runserver 8001
```

- 🌍 Página local: `http://127.0.0.1:8001`
- 📄 Plantilla: `tasador/templates/tasador/index.html`
- 🚀 En producción se sirve con **gunicorn** (`gunicorn config.wsgi --bind 0.0.0.0:$PORT`).

> ⚠️ Backend y frontend deben correr en **puertos distintos** en local (8000 y 8001).

---

## 🤖 2. Chatbot de Telegram

Chatbot creado para **Telegram**.

- 📁 Ubicación: `ml_models/chatbot/`
- 🐍 Archivo principal: `bot.py`

### ▶️ Ejecución

```bash
cd ml_models/chatbot
python bot.py
```

> 🔑 **Importante:** el token del bot no se debe subir a GitHub. Guárdalo en una variable de entorno o en un archivo `.env` incluido en el `.gitignore`.

---

## 👁️ 3. Visión por Computador

Detección de rostros con **OpenCV** en un notebook (`main.ipynb`), usando el clasificador `haarcascade_frontalface_default.xml` sobre la imagen `faces.webp`.

🌐 **Despliegue:** https://t3-ml-iota.vercel.app/

---

## 🌳 4. Random Forest

Carpeta con el modelo de **Random Forest** del proyecto (`ml_models/random_forest`).

- 🐍 App de Streamlit: `3.Predecir_enfermedad.py`

🌐 **Despliegue:** https://mapu0825-t3--ml-modelsrandom-forest3-predecir-enfermedad-crujc5.streamlit.app/

---

## 🛠️ Tecnologías utilizadas

| Categoría | Herramientas |
|---|---|
| 🐍 Lenguaje | Python 3.14 |
| 🧠 Machine Learning | scikit-learn, joblib |
| ⚙️ API | FastAPI, Uvicorn |
| 🖥️ Web | Django, gunicorn, Streamlit |
| 👁️ Visión | OpenCV |
| 🤖 Bot | Telegram |
| 🐳 Contenedores | Docker |
| ☁️ Despliegue | Railway, Vercel, Streamlit Community Cloud |
| 🧰 Herramientas | VS Code, Git, GitHub, entorno virtual `.venv` |

---

## 💻 Instalación local

```bash
# 1️⃣ Clonar el repositorio
git clone https://github.com/Mapu0825/t3_ml.git
cd t3_ml

# 2️⃣ Crear y activar el entorno virtual (Windows PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3️⃣ Instalar dependencias del backend
pip install -r ml_models/linear_regression/backend/requirements.txt
```

---

## 📌 Notas y aprendizajes

- 🧭 Usar siempre el intérprete de `.venv` en VS Code (**Python: Select Interpreter**) para evitar el error `ModuleNotFoundError`.
- 📂 Las rutas del modelo se definen con `Path(__file__).parent` para que funcionen sin importar desde dónde se ejecute.
- 🔌 FastAPI y Django no pueden compartir el mismo puerto en local.
- 🧩 En Railway, cada carpeta del repositorio se despliega como un servicio aparte indicando su **Root Directory**.
- 🚫 No subir `__pycache__/`, `.venv/`, `db.sqlite3` ni tokens al repositorio.

---

## 👩‍💻 Autora

**María Paula Rivera**
🐙 GitHub: [@Mapu0825](https://github.com/Mapu0825)

⭐ Proyecto realizado con fines académicos.
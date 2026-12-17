# AEV5

Aplicación web comprende imágenes y texto.

**URL pública:** <https://digaev5-production.up.railway.app/>

## Tecnologías
- **Gradio**: interfaz web.
- **API de Gemini** (`gemini-3.5-flash-lite`): modelo multimodal que entiende texto e imágenes.
- **RAG**: busca en `data/apuntes.txt` las frases relacionadas con la pregunta.
- **Railway**: publicación en la nube.


## Estructura
```
MPDAEV5/
├── AEV5.py            # Interfaz Gradio (arranque)
├── src/
│   ├── config.py      # Configuración: clave, modelo, rutas y puerto
│   ├── ai.py          # Llamada al modelo y montaje del prompt
│   └── rag.py         # Búsqueda en los apuntes
├── data/apuntes.txt   # Base de conocimiento del RAG
├── docs/capturas/     # Capturas de las pruebas
├── requirements.txt   # Dependencias
├── railway.json       # Comando de arranque en Railway
├── .python-version    # Versión de Python
└── .env.example       # Plantilla de variables
```

## Ejecutar en local
1. Crea el entorno e instala las dependencias:
   ```
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```
2. Copia `.env.example` como `.env` y pon tu clave de https://aistudio.google.com/api-keys
3. Arranca la aplicación:
   ```
   .\.venv\Scripts\python.exe AEV5.py
   ```
4. Abre http://localhost:7860


## Errores frecuentes
| Error | Causa |
|---|---|
| Cuota agotada (429) | Se ha superado el límite gratuito: esperar |
| Modelo no encontrado (404) | El nombre del modelo no existe para la clave |
| Clave no válida (400/403) | Revisar `GEMINI_API_KEY` |
| Application failed to respond | Puerto o `server_name` incorrectos |

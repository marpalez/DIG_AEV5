import gradio as gr

from src.ai import ask_model, build_prompt
from src.config import BASE_DIR, PORT
from src.rag import buscar_contexto, cargar_apuntes


def procesar(pregunta, imagen):
    pregunta = pregunta.strip()

    if pregunta == "" and imagen is None:
        return "ERROR: escribe una pregunta o sube una imagen."

    if pregunta == "":
        pregunta = "Explica el contexto de la imagen brevemente."

    contexto = buscar_contexto(pregunta, cargar_apuntes())
    return ask_model(build_prompt(pregunta, contexto), imagen)


app = gr.Interface(
    fn=procesar,
    inputs=[
        gr.Textbox(label="Pregunta"),
        gr.Image(label="Sube una captura del error", type="pil"),
    ],
    outputs=gr.Textbox(label="Respuesta", lines=15),
    title="Debugger AEV5",
    description="Escribe una pregunta o sube una captura de un error de Python.",
    examples=[["", str(BASE_DIR / "assets" / "captura_error.png")]],
    flagging_mode="never",
)

app.launch(
    server_name="0.0.0.0",
    server_port=PORT,
    max_file_size="10mb",
)
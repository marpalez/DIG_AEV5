from google import genai
from google.genai import errors

from src.config import GEMINI_API_KEY, MODEL
from src.memoria import load_memory

def ask_model(prompt, imagen=None):
    try:
        cliente = genai.Client(api_key=GEMINI_API_KEY)

        if imagen is None:
            contenido = prompt
        else:
            contenido = [imagen, prompt]

        respuesta = cliente.models.generate_content(model=MODEL, contents=contenido)
        return respuesta.text

    except errors.APIError as error:
        if error.code == 429:
            return "ERROR: cuota agotada. Espera un poco y vuelve a intentarlo."
        if error.code in (400, 401, 403):
            return "ERROR: la clave de la API no es válida."
        return f"ERROR del modelo (código {error.code})."

    except Exception:
        return "ERROR: no se pudo conectar con el modelo. Revisa la clave y la conexión."



def build_prompt(question, contexto):
    return (f"Eres un tutor de programación de DAM. Responde claro o describe la imágen, en máximo 6 frases.\n\n"
            f"Apuntes:\n{contexto}\n\n"
            f"Pregunta: {question}")
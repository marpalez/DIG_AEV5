from src.config import APUNTES_FILE

def cargar_apuntes():
    if not APUNTES_FILE.exists():
        return ""
    return APUNTES_FILE.read_text(encoding="utf-8")

def buscar_contexto(consulta, apuntes):
    palabras = [p for p in consulta.lower().split()]
    fragmentos = apuntes.split(".")
    resultados = []

    for fragmento in fragmentos:
        fragmento = fragmento.strip()
        if not fragmento:
            continue
        if any(palabra in fragmento.lower() for palabra in palabras):
            resultados.append(fragmento)

    return ". ".join(resultados[:3])
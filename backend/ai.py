import os
import json
import requests

from dotenv import load_dotenv

load_dotenv()

OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://localhost:11434/api/generate"
)

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "llama3.2"
)


def extraer_datos_con_ia(texto, campos):

    campos_texto = "\n".join(
        f"- {campo}"
        for campo in campos
    )

    prompt = f"""
Necesito extraer información de un documento.

Los campos que necesito obtener son:

{campos_texto}

Texto del documento:

--------------------

{texto}

--------------------

Devolvé ÚNICAMENTE un objeto JSON válido.

No agregues explicaciones.
No agregues markdown.
No inventes información.

Si un campo no aparece en el documento,
utilizá null.

El JSON debe tener exactamente los campos solicitados.
"""

    respuesta = requests.post(
        OLLAMA_URL,
        json={
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False,
            "format": "json"
        },
        timeout=120
    )

    respuesta.raise_for_status()

    contenido = respuesta.json()["response"]

    datos = json.loads(contenido)

    return datos
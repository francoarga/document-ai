import os
import tempfile

from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse

from database import (
    crear_tabla,
    guardar_documento,
    obtener_documentos
)

from pdf_processor import extraer_texto_pdf

from ai import extraer_datos_con_ia

from excel import generar_excel


app = FastAPI(
    title="Document AI",
    description="Sistema de extracción de información de PDFs mediante IA"
)


# =====================================================
# CORS
# =====================================================

app.add_middleware(
    CORSMiddleware,

    allow_origins=[
        "http://localhost:5173"
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)


# =====================================================
# INICIO
# =====================================================

@app.on_event("startup")
def startup():

    crear_tabla()


# =====================================================
# ESTADO
# =====================================================

@app.get("/")
def inicio():

    return {
        "mensaje": "Document AI funcionando"
    }


# =====================================================
# PROCESAR PDF
# =====================================================

@app.post("/procesar")
async def procesar_pdf(
    archivo: UploadFile = File(...),
    campos: str = Form(...)
):

    if not archivo.filename.lower().endswith(".pdf"):

        return {
            "error": "El archivo debe ser PDF"
        }


    lista_campos = [
        campo.strip()
        for campo in campos.split(",")
        if campo.strip()
    ]


    if not lista_campos:

        return {
            "error": "Debe indicar al menos un campo"
        }


    # ================================================
    # GUARDAR PDF TEMPORALMENTE
    # ================================================

    contenido = await archivo.read()

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    ) as temporal:

        temporal.write(contenido)

        ruta_pdf = temporal.name


    try:

        # ============================================
        # EXTRAER TEXTO
        # ============================================

        texto = extraer_texto_pdf(ruta_pdf)


        if not texto.strip():

            return {
                "error": "No se pudo extraer texto del PDF"
            }


        # ============================================
        # IA
        # ============================================

        datos = extraer_datos_con_ia(
            texto,
            lista_campos
        )


        # ============================================
        # BASE DE DATOS
        # ============================================

        documento_id = guardar_documento(
            archivo.filename,
            datos
        )


        return {

            "mensaje": "Documento procesado correctamente",

            "id": documento_id,

            "archivo": archivo.filename,

            "datos": datos

        }


    finally:

        if os.path.exists(ruta_pdf):

            os.remove(ruta_pdf)


# =====================================================
# OBTENER DATOS
# =====================================================

@app.get("/documentos")
def documentos():

    return obtener_documentos()


# =====================================================
# EXPORTAR EXCEL
# =====================================================

@app.get("/exportar")
def exportar():

    documentos = obtener_documentos()

    archivo = generar_excel(documentos)

    return StreamingResponse(
        archivo,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={
            "Content-Disposition":
                "attachment; filename=documentos.xlsx"
        }
    )
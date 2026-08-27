import pdfplumber


def extraer_texto_pdf(ruta_pdf):

    texto = ""

    with pdfplumber.open(ruta_pdf) as pdf:

        for pagina in pdf.pages:

            pagina_texto = pagina.extract_text()

            if pagina_texto:

                texto += pagina_texto
                texto += "\n"

    return texto
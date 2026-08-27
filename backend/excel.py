import pandas as pd

from io import BytesIO


def generar_excel(documentos):

    filas = []

    for documento in documentos:

        fila = {
            "ID": documento["id"],
            "Archivo": documento["nombre_archivo"]
        }

        fila.update(documento["datos"])

        filas.append(fila)

    df = pd.DataFrame(filas)

    archivo = BytesIO()

    with pd.ExcelWriter(
        archivo,
        engine="openpyxl"
    ) as writer:

        df.to_excel(
            writer,
            index=False,
            sheet_name="Datos"
        )

    archivo.seek(0)

    return archivo
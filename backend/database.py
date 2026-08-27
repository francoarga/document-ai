import os
import json
import psycopg

from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")


def get_connection():
    return psycopg.connect(DATABASE_URL)


def crear_tabla():

    conn = get_connection()

    with conn.cursor() as cur:

        cur.execute("""
            CREATE TABLE IF NOT EXISTS documentos (
                id SERIAL PRIMARY KEY,
                nombre_archivo TEXT NOT NULL,
                datos JSONB NOT NULL,
                fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

    conn.commit()
    conn.close()


def guardar_documento(nombre_archivo, datos):

    conn = get_connection()

    with conn.cursor() as cur:

        cur.execute(
            """
            INSERT INTO documentos (nombre_archivo, datos)
            VALUES (%s, %s)
            RETURNING id
            """,
            (nombre_archivo, json.dumps(datos))
        )

        documento_id = cur.fetchone()[0]

    conn.commit()
    conn.close()

    return documento_id


def obtener_documentos():

    conn = get_connection()

    with conn.cursor() as cur:

        cur.execute("""
            SELECT id, nombre_archivo, datos, fecha_creacion
            FROM documentos
            ORDER BY id DESC
        """)

        registros = cur.fetchall()

    conn.close()

    resultado = []

    for registro in registros:

        resultado.append({
            "id": registro[0],
            "nombre_archivo": registro[1],
            "datos": registro[2],
            "fecha_creacion": registro[3]
        })

    return resultado
import { useEffect, useState } from "react";
import "./App.css";

function App() {
    const [archivo, setArchivo] = useState(null);

    const [campos, setCampos] = useState(
        "Nombre, DNI, CUIL, Distrito, Nivel, Cargo, Puntaje, Antiguedad"
    );

    const [documentos, setDocumentos] = useState([]);

    const [cargando, setCargando] = useState(false);

    const [mensaje, setMensaje] = useState("");


    // =================================================
    // CARGAR DOCUMENTOS
    // =================================================

    const cargarDocumentos = async () => {
        try {
            const respuesta = await fetch(
                "http://127.0.0.1:8000/documentos"
            );

            const datos = await respuesta.json();

            setDocumentos(datos);

        } catch (error) {
            console.error("Error cargando documentos:", error);
        }
    };


    useEffect(() => {
        cargarDocumentos();
    }, []);


    // =================================================
    // PROCESAR PDF
    // =================================================

    const procesar = async () => {

        if (!archivo) {
            setMensaje("Seleccioná un PDF.");
            return;
        }

        if (!campos.trim()) {
            setMensaje("Indicá los campos que querés extraer.");
            return;
        }

        setCargando(true);
        setMensaje("Procesando PDF con IA...");


        const formulario = new FormData();

        formulario.append(
            "archivo",
            archivo
        );

        formulario.append(
            "campos",
            campos
        );


        try {

            const respuesta = await fetch(
                "http://127.0.0.1:8000/procesar",
                {
                    method: "POST",
                    body: formulario
                }
            );


            const resultado = await respuesta.json();


            if (resultado.error) {

                setMensaje(
                    "Error: " + resultado.error
                );

            } else {

                setMensaje(
                    "Documento procesado correctamente."
                );

                setArchivo(null);

                // Limpiar el input de archivo
                const inputArchivo =
                    document.getElementById("archivo");

                if (inputArchivo) {
                    inputArchivo.value = "";
                }

                cargarDocumentos();
            }


        } catch (error) {

            console.error(error);

            setMensaje(
                "No se pudo conectar con el backend."
            );

        } finally {

            setCargando(false);
        }
    };


    // =================================================
    // DESCARGAR EXCEL
    // =================================================

    const descargarExcel = () => {

        window.open(
            "http://127.0.0.1:8000/exportar",
            "_blank"
        );
    };


    // =================================================
    // INTERFAZ
    // =================================================

    return (
        <div className="container">

            <h1>
                Document AI
            </h1>


            <p className="descripcion">
                Extraé información de documentos PDF
                utilizando inteligencia artificial.
            </p>


            {/* =========================================
                PROCESAR DOCUMENTO
            ========================================= */}

            <div className="card">

                <h2>
                    Procesar documento
                </h2>


                <label htmlFor="archivo">
                    Archivo PDF
                </label>


                <input
                    id="archivo"
                    type="file"
                    accept=".pdf"
                    onChange={(e) => {

                        if (e.target.files.length > 0) {
                            setArchivo(e.target.files[0]);
                        }

                    }}
                />


                <label htmlFor="campos">
                    Información a extraer
                </label>


                <textarea
                    id="campos"
                    value={campos}
                    onChange={(e) =>
                        setCampos(e.target.value)
                    }
                    placeholder="Ejemplo: Nombre, DNI, Cargo"
                />


                <button
                    onClick={procesar}
                    disabled={cargando}
                >

                    {cargando
                        ? "Procesando..."
                        : "Procesar PDF"
                    }

                </button>


                {mensaje && (
                    <p className="mensaje">
                        {mensaje}
                    </p>
                )}

            </div>


            {/* =========================================
                DOCUMENTOS
            ========================================= */}

            <div className="card">

                <div className="titulo-tabla">

                    <h2>
                        Documentos procesados
                    </h2>


                    <button
                        onClick={descargarExcel}
                    >
                        Descargar Excel
                    </button>

                </div>


                {documentos.length === 0 ? (

                    <p>
                        Todavía no hay documentos.
                    </p>

                ) : (

                    <div className="tabla-container">

                        <table>

                            <thead>

                                <tr>

                                    <th>
                                        ID
                                    </th>

                                    <th>
                                        Archivo
                                    </th>

                                    <th>
                                        Datos
                                    </th>

                                </tr>

                            </thead>


                            <tbody>

                                {documentos.map((documento) => (

                                    <tr key={documento.id}>

                                        <td>
                                            {documento.id}
                                        </td>


                                        <td>
                                            {documento.nombre_archivo}
                                        </td>


                                        <td>

                                            {Object.entries(
                                                documento.datos
                                            ).map(
                                                ([clave, valor]) => (

                                                    <div
                                                        key={clave}
                                                    >

                                                        <strong>
                                                            {clave}:
                                                        </strong>{" "}

                                                        {valor ?? "-"}

                                                    </div>

                                                )
                                            )}

                                        </td>

                                    </tr>

                                ))}

                            </tbody>

                        </table>

                    </div>

                )}

            </div>

        </div>
    );
}


export default App;
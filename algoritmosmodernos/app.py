import os
import tempfile
import rsa
from flask import Flask, request, jsonify, send_file, render_template
from flask_cors import CORS

from encriptamientoasimetrico import llave_publica, llave_privateda, hash_documentos
app = Flask(__name__)
CORS(app)

PUBLIC_KEY_PATH = "public_key1.pem"
PRIVATE_KEY_PATH = "private_key1.pem"


def _asegurar_bytes_hash(valor_hash) -> bytes:
    if isinstance(valor_hash, bytes):
        return valor_hash
    if isinstance(valor_hash, str):
        return valor_hash.encode("utf-8")
    raise TypeError("hash_documentos debe devolver bytes o str")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generar-llaves", methods=["POST"])
def generar_llaves_api():
    try:
        public_key, private_key = rsa.newkeys(2048)
        with open(PUBLIC_KEY_PATH, "wb") as f:
            f.write(public_key.save_pkcs1(format="PEM"))
        with open(PRIVATE_KEY_PATH, "wb") as f:
            f.write(private_key.save_pkcs1(format="PEM"))
        return jsonify({"mensaje": "Llaves RSA generadas y guardadas correctamente."})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/firmar", methods=["POST"])
def firmar_api():
    if "documento" not in request.files:
        return jsonify({"error": "No se envió ningún documento"}), 400

    file = request.files["documento"]
    if not file.filename:
        return jsonify({"error": "Nombre de archivo inválido"}), 400

    temp_doc_path = None
    temp_firma_path = None

    try:
        with tempfile.NamedTemporaryFile(delete=False) as tmp_doc:
            file.save(tmp_doc.name)
            temp_doc_path = tmp_doc.name

        priv_key = llave_privateda()
        hash_doc = _asegurar_bytes_hash(hash_documentos(temp_doc_path))

        # Firmar con la llave privada usando SHA-256
        firma = rsa.sign(hash_doc, priv_key, "SHA-256")

        with tempfile.NamedTemporaryFile(delete=False, suffix=".sig") as tmp_sig:
            tmp_sig.write(firma)
            temp_firma_path = tmp_sig.name

        nombre_descarga = f"{os.path.splitext(file.filename)[0]}.sig"
        return send_file(
            temp_firma_path,
            as_attachment=True,
            download_name=nombre_descarga,
            mimetype="application/octet-stream",
        )
    except Exception as e:
        if temp_firma_path and os.path.exists(temp_firma_path):
            os.remove(temp_firma_path)
        return jsonify({"error": str(e)}), 500
    finally:
        if temp_doc_path and os.path.exists(temp_doc_path):
            os.remove(temp_doc_path)


@app.route("/verificar", methods=["POST"])
def verificar_api():
    if "documento" not in request.files or "firma" not in request.files:
        return jsonify({"error": "Faltan archivos (documento o firma)"}), 400

    doc_file = request.files["documento"]
    firma_file = request.files["firma"]

    if not doc_file.filename:
        return jsonify({"error": "Nombre de documento inválido"}), 400

    temp_doc_path = None

    try:
        with tempfile.NamedTemporaryFile(delete=False) as tmp_doc:
            doc_file.save(tmp_doc.name)
            temp_doc_path = tmp_doc.name

        pub_key = llave_publica()
        hash_doc = _asegurar_bytes_hash(hash_documentos(temp_doc_path))
        firma_data = firma_file.read()

        # Verificar la firma con la llave pública
        rsa.verify(hash_doc, firma_data, pub_key)

        return jsonify({
            "valido": True,
            "mensaje": "La firma es válida, el documento no ha sido alterado."
        })
    except rsa.VerificationError:
        return jsonify({
            "valido": False,
            "mensaje": "La firma NO es válida, el documento ha sido alterado o la firma no corresponde."
        })
    except Exception as e:
        return jsonify({
            "valido": False,
            "mensaje": f"Error al verificar la firma: {str(e)}"
        }), 500
    finally:
        if temp_doc_path and os.path.exists(temp_doc_path):
            os.remove(temp_doc_path)


@app.route("/favicon.ico")
def favicon():
    return "", 204


if __name__ == "__main__":
    app.run(port=5000, debug=True)
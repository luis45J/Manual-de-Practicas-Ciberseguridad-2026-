import os
import rsa
from flask import Flask, request, jsonify, send_file, render_template
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Importar las funciones de tu módulo existente
from encriptamientoasimetrico import llave_publica, llave_privateda, hash_documentos

# Ruta principal para servir la interfaz web directamente
@app.route('/')
def index():
    return render_template('index.html')

# Endpoint para la generación de llaves
@app.route('/generar-llaves', methods=['POST'])
def generar_llaves_api():
    try:
        public_key, private_key = rsa.newkeys(2048)
        with open("public_key1.pem", "wb") as f:
            f.write(public_key.save_pkcs1(format='PEM'))
        with open("private_key1.pem", "wb") as f:
            f.write(private_key.save_pkcs1(format='PEM'))
        return jsonify({"mensaje": "Llaves RSA generadas y guardadas correctamente."})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Endpoint para firmar documentos
@app.route('/firmar', methods=['POST'])
def firmar_api():
    if 'documento' not in request.files:
        return jsonify({"error": "No se envió ningún documento"}), 400

    file = request.files['documento']
    temp_path = "temp_" + file.filename
    file.save(temp_path)

    try:
        pub_key = llave_publica()
        hash_doc = hash_documentos(temp_path)
        firma = rsa.encrypt(hash_doc, pub_key)
        
        firma_path = "firma_imagen.bin"
        with open(firma_path, "wb") as f:
            f.write(firma)

        os.remove(temp_path)
        return send_file(firma_path, as_attachment=True)
    except Exception as e:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        return jsonify({"error": str(e)}), 500

# Endpoint para verificar la integridad
@app.route('/verificar', methods=['POST'])
def verificar_api():
    if 'documento' not in request.files or 'firma' not in request.files:
        return jsonify({"error": "Faltan archivos"}), 400

    doc_file = request.files['documento']
    firma_file = request.files['firma']

    temp_doc = "temp_ver_" + doc_file.filename
    doc_file.save(temp_doc)

    try:
        priv_key = llave_privateda()
        hash_doc = hash_documentos(temp_doc)
        firmar_documento_data = firma_file.read()
        
        hash_firma_verificada = rsa.decrypt(firmar_documento_data, priv_key)

        os.remove(temp_doc)
        if hash_doc == hash_firma_verificada:
            return jsonify({"valido": True, "mensaje": "La firma es válida, el documento no ha sido alterado."})
        else:
            return jsonify({"valido": False, "mensaje": "La firma NO es válida, el documento ha sido alterado."})
    except Exception as e:
        if os.path.exists(temp_doc):
            os.remove(temp_doc)
        return jsonify({"valido": False, "mensaje": f"Error al verificar la firma: {str(e)}"})

# Manejo opcional del favicon para evitar respuestas 404 en la consola
@app.route('/favicon.ico')
def favicon():
    return '', 204

if __name__ == '__main__':
    app.run(port=5000, debug=True)
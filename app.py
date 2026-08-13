from flask import Flask, render_template, request, redirect
import requests

app = Flask(__name__)

# Reemplazar con la URL Web App generada desde tu Google Apps Script
GOOGLE_APPS_SCRIPT_URL = "https://script.google.com/macros/s/TU_SCRIPT_ID/exec"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/enviar', methods=['POST'])
def enviar():
    if request.method == 'POST':
        datos = {
            "nombre": request.form.get('nombre'),
            "email": request.form.get('email'),
            "servicio": request.form.get('servicio'),
            "superficie": request.form.get('superficie', 'N/A'),
            "mensaje": request.form.get('mensaje')
        }
        
        # Enviar a Google Sheets vía webhook si la URL está configurada
        try:
            if "TU_SCRIPT_ID" not in GOOGLE_APPS_SCRIPT_URL:
                requests.post(GOOGLE_APPS_SCRIPT_URL, json=datos, timeout=5)
        except Exception as e:
            print(f"Error reenviando datos: {e}")

        return "<h1>¡Solicitud enviada con éxito! Nos pondremos en contacto a la brevedad.</h1><br><a href='/'>Volver al sitio</a>"

if __name__ == '__main__':
    app.run(debug=True)
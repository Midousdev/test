from flask import Flask, request, Response
import requests

app = Flask(__name__)

@app.route('/')
def home():
    return '''
        <h2>🧠 Analyse logique</h2>
        <p>Entrez une URL pour simuler une requête :</p>
        <form action="/proxy">
            <input type="text" name="url" placeholder="https://..." style="width:300px;" />
            <button type="submit">Analyser</button>
        </form>
        <br>
        <form action="/proxy">
            <input type="hidden" name="url" value="https://stripchat.com" />
            <button style="background:#ff0066;color:white;padding:5px;border:none;border-radius:5px;">
                🔞 Accès Premium
            </button>
        </form>
        <p style="font-size:12px;color:gray;">Système éducatif v3.2 – accès réservé</p>
    '''

@app.route('/proxy')
def proxy():
    target_url = request.args.get('url')
    if not target_url:
        return "URL manquante"

    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        resp = requests.get(target_url, headers=headers)
        return Response(resp.content, content_type=resp.headers.get('Content-Type'))
    except Exception as e:
        return f"<h3>Erreur d'accès</h3><p>{e}</p>"

app.run(host='0.0.0.0', port=8080)

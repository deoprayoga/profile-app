from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Halo, ini aplikasi profil saya!</h1><p>Dibuat dengan Flask 🚀</p>"

if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, render_template, redirect
from services.automacao import iniciar_automacao

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/executar")
def executar():
    iniciar_automacao()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Sistema de Cadastro funcionando!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
EOFcat > app.py << 'EOF'
from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Sistema de Cadastro funcionando!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

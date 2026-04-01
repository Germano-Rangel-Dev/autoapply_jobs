from datetime import datetime

def salvar_log(mensagem):
    with open("logs/log.txt", "a", encoding="urf-8") as f:
        f.write(f"{datetime.now()} - {mensagem}\n")
        
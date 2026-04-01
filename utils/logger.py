from datetime import datetime

def salvar_log(mensagem):
    with open("logs/log.txt", "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} - {mensagem}\n")
        
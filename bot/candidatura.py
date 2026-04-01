from config import DADOS_USUARIO
from utils.logger import salvar_log

def aplicar_vagas(page, vaga):
    try:
        print(f"Aplicando para {vaga['cargo']}")
        
        page.goto("https://example.com/form")
        
        page.fill("#nome", DADOS_USUARIO["nome"])
        page.fill("#email", DADOS_USUARIO["email"])
        page.fill("#telefone", DADOS_USUARIO["telefone"])
        
        page.fill("#cargo", vaga["cargo"])
        
        page.click("#enviar")
        
        salvar_log(f"Sucesso: {vaga['cargo']}")
    except Exception as e:
        salvar_log(f"Erro em {vaga['cargo']}: {str(e)}")    
        
from bot.navegador import iniciar_navegador
from bot.candidatura import aplicar_vagas
from utils.leitor_csv import ler_vagas

def main():
    vagas = ler_vagas("vagas.csv")
    playwright, browser, page = iniciar_navegador()
    
    for vaga in vagas:
        aplicar_vagas(page, vaga)
        
    browser.close()
    playwright.stop()
    
if __name__ == "__main__":
    main()        
        
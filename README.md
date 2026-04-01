# 🚀 AutoApply AI

Sistema completo de automação inteligente para candidaturas em vagas de emprego, desenvolvido com **Python, Playwright e Flask**.

Este projeto simula um bot capaz de ler vagas de um arquivo, acessar páginas web automaticamente, preencher formulários e registrar logs — tudo através de uma interface web simples e funcional.

---

## 🎯 Objetivo

Demonstrar habilidades práticas em:

* Automação Web com Playwright
* Backend com Flask
* Manipulação de dados com Pandas
* Estruturação profissional de projetos Python
* Integração entre frontend e backend
* Organização para projetos escaláveis (SaaS-ready)

---

## 🧠 Funcionalidades

* ✅ Leitura de vagas via arquivo CSV
* ✅ Automação de preenchimento de formulários
* ✅ Interface web com botão de execução
* ✅ Registro de logs das ações
* ✅ Arquitetura modular (bot / services / utils)
* ✅ Fácil expansão para integração com APIs reais

---

## 🏗️ Arquitetura do Projeto

```bash
autoapply-ai/
│
├── app.py                # Interface web (Flask)
├── config.py            # Configurações do usuário
├── vagas.csv            # Lista de vagas
├── requirements.txt     # Dependências
│
├── bot/                 # Camada de automação
│   ├── navegador.py
│   ├── candidatura.py
│
├── services/            # Regras de negócio
│   ├── automacao.py
│
├── utils/               # Utilitários
│   ├── leitor_csv.py
│   ├── logger.py
│
├── templates/           # Frontend (HTML)
│   ├── index.html
│
├── static/              # Estilo (CSS)
│   ├── style.css
│
└── logs/
    └── log.txt          # Histórico de execuções
```

---

## ⚙️ Tecnologias utilizadas

* Python 3.11+
* Flask
* Playwright
* Pandas
* HTML5 + CSS3

---

## 🚀 Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/SEU_USUARIO/autoapply-ai.git
cd autoapply-ai
```

---

### 2. Crie um ambiente virtual

```bash
python -m venv venv
```

---

### 3. Ative o ambiente virtual

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/Mac:**

```bash
source venv/bin/activate
```

---

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

---

### 5. Instale os navegadores do Playwright

```bash
playwright install
```

---

### 6. Execute o projeto

```bash
python app.py
```

---

### 7. Acesse no navegador

```text
http://127.0.0.1:5000
```

---

## 📊 Como o sistema funciona

1. O sistema lê o arquivo `vagas.csv`
2. O usuário inicia a automação pela interface web
3. O bot abre um navegador controlado
4. Os dados são preenchidos automaticamente
5. Cada ação é registrada no arquivo de log

---

## 🧪 Exemplo de vagas.csv

```csv
cargo,empresa
Desenvolvedor Python,Empresa X
Analista de Dados,Empresa Y
```

---

## 🧾 Logs

As execuções são registradas em:

```bash
logs/log.txt
```

Exemplo:

```text
2026-03-31 10:22:10 - Sucesso: Desenvolvedor Python
2026-03-31 10:22:15 - Erro: Analista de Dados
```

---

## ⚠️ Possíveis problemas e soluções

### ❌ Erro de importação do Playwright

✔️ Use:

```python
from playwright.sync_api import sync_playwright
```

---

### ❌ Problemas com versão do Python

✔️ Recomendado:

* Python 3.11 ou 3.12

---

### ❌ Navegador não abre

✔️ Execute:

```bash
playwright install
```

---

## 🔥 Melhorias futuras

* 🔐 Sistema de login
* 🌐 Integração com LinkedIn
* 📊 Dashboard com métricas
* ☁️ Deploy em nuvem (Render / Railway)
* 📱 Transformação em aplicativo mobile
* 🤖 Estratégias anti-bloqueio

---

## 💼 Valor para portfólio

Este projeto demonstra:

* Automação real de processos
* Integração de múltiplas tecnologias
* Organização profissional de código
* Pensamento escalável (SaaS)

---

## 👨‍💻 Autor

**Germano Rangel**

---

## 📌 Observação

Este projeto tem fins educacionais e demonstrativos.
>>>>>>> 4106eb0fed5a4aa348317c97d2f936885c009409

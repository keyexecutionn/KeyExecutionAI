# KeyExecutionAI
My first IA for helping me in my pentest work in my terminal, so i hope this was useful to anothers pentesters

# 🔴 KeyExecution AI (Kx AI)

### Artificial Intelligence • Cybersecurity • Python

> Uma inteligência artificial desenvolvida em Python, integrada à API da OpenAI, com foco em programação, cibersegurança, automação e análise técnica.

---

## 🧠 Sobre o projeto

A **KeyExecution AI** é um projeto de inteligência artificial que busca combinar modelos de linguagem com ferramentas próprias de desenvolvimento e cibersegurança.

O objetivo é construir um assistente inteligente capaz de interpretar solicitações, manter contexto de conversas e futuramente interagir com ferramentas de análise de segurança.

## ⚙️ Tecnologias

- Python 3
- OpenAI API
- OpenAI Python SDK
- Python-dotenv
- Rich
- JSON

## 📁 Estrutura do projeto

```text
Kx-AI/
│
├── main.py
├── .env
├── .gitignore
├── requirements.txt
│
├── core/
│   ├── __init__.py
│   └── assistant.py
│
├── assets/
│   └── logo.png
│
├── memory/
│   └── history.json
│
└── venv/
```

## 🚀 Instalação

### 1. Clonar o repositório

```bash
git clone https://github.com/keyexecutionn/Kx-AI.git
cd Kx-AI
```

### 2. Criar ambiente virtual

```bash
python -m venv venv
```

### 3. Ativar ambiente virtual

Para Fish Shell:

```fish
source venv/bin/activate.fish
```

Para Bash:

```bash
source venv/bin/activate
```

### 4. Instalar dependências

```bash
pip install -r requirements.txt
```

### 5. Configurar API

Crie um arquivo `.env` na raiz do projeto:

```env
OPENAI_API_KEY=sua_api_key
```

**Importante:** nunca compartilhe sua API Key ou envie o arquivo `.env` para o GitHub.

### 6. Executar

```bash
python3 main.py
```

## 💬 Comandos

| Comando | Função |
|---|---|
| `/clear` | Limpar histórico da conversa |
| `/exit` | Encerrar a aplicação |
| `/quit` | Encerrar a aplicação |

## 🛡️ Funcionalidades

### Implementadas
- [x] Integração com OpenAI API
- [x] Interface de terminal
- [x] Histórico persistente em JSON
- [x] Respostas formatadas em Markdown
- [x] Personalidade própria

### Em desenvolvimento
- [ ] Memória contextual avançada
- [ ] Análise de código Python
- [ ] Scanner de portas
- [ ] Análise de vulnerabilidades
- [ ] Integração com ferramentas Linux
- [ ] Sistema de plugins
- [ ] Interface gráfica
- [ ] Agente autônomo com execução controlada

## 🏗️ Roadmap

**Fase 1 — Foundation**
- Configuração da API
- Estrutura modular
- Interface CLI

**Fase 2 — Intelligence**
- Memória de longo prazo
- Gerenciamento de contexto
- Especialização técnica

**Fase 3 — Security**
- Ferramentas próprias de análise
- Reconhecimento de serviços
- Auditoria de segurança autorizada

**Fase 4 — Autonomous Agent**
- Orquestração de ferramentas
- Planejamento de tarefas
- Execução controlada
- Relatórios técnicos

## 🔐 Segurança e responsabilidade

A Kx AI é desenvolvida com finalidade educacional e de pesquisa em segurança da informação.

Ferramentas de análise devem ser utilizadas somente em sistemas próprios ou com autorização explícita.

## 👨‍💻 Desenvolvedor

**KeyExecution**

Python • Artificial Intelligence • Cybersecurity

---

<p align="center">
  <b>KEYEXECUTION AI</b><br>
  <i>Think. Analyze. Execute.</i>
</p>


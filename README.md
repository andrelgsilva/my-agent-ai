# 🤖 Agent AI — Agente Inteligente com LangChain + Groq

## 👥 Equipe

| Nome | Contato |
|---|---|
| Andre Luis | andrelmss.gomes021@gmail.com |
| Vinicius Miranda | viniciusmiranda99@gmail.com |

---

> Um agente conversacional que decide automaticamente entre responder com um LLM ou usar uma calculadora, dependendo do tipo de pergunta recebida.

---

## ✨ O que ele faz

Você digita qualquer coisa. O agente pensa. E escolhe:

| Tipo de entrada | Ferramenta usada |
|---|---|
| `"Quanto é 15 * (3 + 7)?"` | 🧮 Calculadora segura (AST) |
| `"Quem foi Alan Turing?"` | 🧠 LLM (Llama 3.3 70B via Groq) |
| `"Me explique machine learning"` | 🧠 LLM (Llama 3.3 70B via Groq) |
| `"Calcule 2 ** 10 + 500 / 4"` | 🧮 Calculadora segura (AST) |

Tudo isso sem você precisar dizer qual ferramenta usar — o próprio agente decide.

---

## 🧠 Como funciona

O agente usa o padrão **ReAct** (Reasoning + Acting):

```
Thought   →  raciocina sobre o que fazer
Action    →  chama uma ferramenta
Observation → lê o resultado
Final Answer → responde ao usuário
```

Exemplo real para `"Quanto é 2 ** 10?"`:

```
Thought: Preciso calcular 2 elevado a 10. Vou usar a Calculadora.
Action: Calculadora
Action Input: 2 ** 10
Observation: 1024
Thought: Tenho o resultado.
Final Answer: 2 elevado a 10 é igual a 1024.
```

---

## 🗂️ Estrutura do projeto

```
my-agent-ai/
├── .venv/         # ambiente virtual (ignorado pelo git)
├── .env           # chave de API (ignorado pelo git)
├── agent.py       # código principal do agente
├── LICENSE        # licença do projeto
├── README.md      # documentação
└── test.py        # testes rápidos
```

---

## ⚙️ Instalação

**1. Clone o repositório e entre na pasta:**

```bash
git clone https://github.com/seu-usuario/my-agent-ai.git
cd my-agent-ai
```

**2. Crie e ative um ambiente virtual:**

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows
```

**3. Instale as dependências:**

```bash
pip install langchain==0.3.0 langchain-core==0.3.0 langchain-community==0.3.0 langchain-groq python-dotenv
```

**4. Configure a chave de API:**

Crie um arquivo `.env` na raiz do projeto:

```env
GROQ_API_KEY=sua_chave_aqui
```

> Obtenha sua chave gratuita em: https://console.groq.com

---

## ▶️ Como usar

```bash
python agent.py
```

O agente entra em loop interativo:

```
Digite um comando (ou 'sair' para encerrar): Quanto é 150 / 3 + 8?
...
Resposta: O resultado é 58.0

Digite um comando (ou 'sair' para encerrar): O que é uma rede neural?
...
Resposta: Uma rede neural é um modelo computacional inspirado...
```

---

## 🔧 Tecnologias utilizadas

| Tecnologia | Papel |
|---|---|
| [LangChain](https://langchain.com) | Framework de orquestração do agente |
| [Groq](https://groq.com) | Inferência ultrarrápida do LLM |
| [Llama 3.3 70B](https://groq.com/models) | Modelo de linguagem (gratuito via Groq) |
| Python `ast` | Avaliação segura de expressões matemáticas |
| python-dotenv | Gerenciamento de variáveis de ambiente |

---

## 🔒 Segurança

A calculadora **não usa `eval()`**. Ela faz o parse da expressão como uma AST (Abstract Syntax Tree) e avalia apenas operações matemáticas permitidas (`+`, `-`, `*`, `/`, `**`). Isso evita execução de código arbitrário.

```python
# ❌ inseguro
eval("__import__('os').system('rm -rf /')")

# ✅ o que usamos — só permite operações matemáticas
ast.parse(expr, mode='eval')
```

---

import os
os.environ["LANGCHAIN_TRACING_V2"] = "false"

from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain.agents import create_react_agent, AgentExecutor
from langchain.tools import Tool
from langchain import hub
import ast, operator

OPS = {
    ast.Add: operator.add, ast.Sub: operator.sub,
    ast.Mult: operator.mul, ast.Div: operator.truediv,
    ast.Pow: operator.pow,  ast.USub: operator.neg,
}

def _eval(node):
    if isinstance(node, ast.Constant): return node.value
    if isinstance(node, ast.BinOp):
        return OPS[type(node.op)](_eval(node.left), _eval(node.right))
    if isinstance(node, ast.UnaryOp):
        return OPS[type(node.op)](_eval(node.operand))
    raise ValueError(f"Operação não permitida: {type(node)}")

def calculadora(expr: str) -> str:
    try:
        expr = expr.strip().strip("'\"")
        tree = ast.parse(expr, mode='eval')
        result = _eval(tree.body)
        if isinstance(result, float):
            return str(round(result, 10))
        return str(result)
    except Exception as e:
        return f"Erro: {e}"

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

def responder_com_llm(pergunta: str) -> str:
    resposta = llm.invoke(pergunta)
    return resposta.content

tools = [
    Tool(
        name="Calculadora",
        func=calculadora,
        description="Use apenas para resolver cálculos matemáticos. Input: '2+2', '10*(3+5)', '2**8'.",
    ),
    Tool(
        name="RespostasGerais",
        func=responder_com_llm,
        description="Use para responder perguntas gerais sobre qualquer tema. Não use para cálculos.",
    ),
]

prompt = hub.pull("hwchase17/react")

agent = create_react_agent(llm, tools, prompt)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True,
    max_iterations=5,
)

while True:
    pergunta = input("\nDigite um comando (ou 'sair' para encerrar): ")
    if pergunta.lower() == "sair":
        break
    resposta = agent_executor.invoke({"input": pergunta})
    print("\nResposta:", resposta["output"])
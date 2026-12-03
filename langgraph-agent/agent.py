"""Tiny LangGraph workflow: retrieve -> generate.  pip install langgraph"""
import pathlib
import sys
from typing import TypedDict

from langgraph.graph import END, StateGraph

sys.path.append(str(pathlib.Path(__file__).resolve().parents[1] / "rag"))
from minimal_rag import build_prompt, call_llm, retrieve  # noqa: E402


class State(TypedDict):
    question: str
    context: list[str]
    answer: str


def retrieve_node(state: State) -> dict:
    return {"context": retrieve(state["question"])}


def generate_node(state: State) -> dict:
    return {"answer": call_llm(build_prompt(state["question"], state["context"]))}


graph = StateGraph(State)
graph.add_node("retrieve", retrieve_node)
graph.add_node("generate", generate_node)
graph.set_entry_point("retrieve")
graph.add_edge("retrieve", "generate")
graph.add_edge("generate", END)
app = graph.compile()

if __name__ == "__main__":
    print(app.invoke({"question": "When does on-call rotate?"})["answer"])

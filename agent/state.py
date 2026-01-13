from typing import TypedDict, Optional
from langchain_core.messages import BaseMessage

class GraphState(TypedDict):
    """
    State schema for the AutoStream conversation graph.
    This state is passed between all nodes in the graph.
    """
    messages: list[BaseMessage]
    intent: str
    lead_data: dict[str, Optional[str]]
    awaiting_field: Optional[str]
    knowledge_context: Optional[str]
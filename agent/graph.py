from langgraph.graph import StateGraph, END
from agent.state import GraphState
from agent.nodes import (
    classify_intent_node,
    handle_greeting_node,
    handle_knowledge_query_node,
    initiate_lead_capture_node,
    collect_lead_info_node,
    execute_lead_capture_node,
    route_by_intent,
    route_lead_collection
)

def create_agent_graph():
    """
    Create the LangGraph workflow for the AutoStream agent.
    
    Graph Structure:
    START -> classify_intent -> [greeting|knowledge|high_intent]
         greeting -> END
         knowledge -> END
         high_intent -> collect_lead -> [collect_more|execute_capture]
              collect_more -> collect_lead (loop)
              execute_capture -> END
    """
    
    # Initialize graph
    workflow = StateGraph(GraphState)
    
    # Add nodes
    workflow.add_node("classify_intent", classify_intent_node)
    workflow.add_node("greeting", handle_greeting_node)
    workflow.add_node("knowledge", handle_knowledge_query_node)
    workflow.add_node("high_intent", initiate_lead_capture_node)
    workflow.add_node("collect_lead", collect_lead_info_node)
    workflow.add_node("execute_capture", execute_lead_capture_node)
    
    # Set entry point
    workflow.set_entry_point("classify_intent")
    
    # Add conditional edges
    workflow.add_conditional_edges(
        "classify_intent",
        route_by_intent,
        {
            "greeting": "greeting",
            "knowledge": "knowledge",
            "high_intent": "high_intent"
        }
    )
    
    # Simple paths to END
    workflow.add_edge("greeting", END)
    workflow.add_edge("knowledge", END)
    
    # Lead capture flow
    workflow.add_edge("high_intent", "collect_lead")
    workflow.add_conditional_edges(
        "collect_lead",
        route_lead_collection,
        {
            "collect_more": "collect_lead",
            "execute_capture": "execute_capture"
        }
    )
    workflow.add_edge("execute_capture", END)
    
    return workflow.compile()
from langchain_core.messages import HumanMessage
from agent.graph import create_agent_graph
from agent.state import GraphState

def main():
    """
    CLI demo of the AutoStream agent.
    """
    print("=" * 60)
    print("AutoStream AI Agent - Social-to-Lead Conversion Demo")
    print("=" * 60)
    print("\nType 'quit' to exit\n")
    
    # Initialize agent
    agent = create_agent_graph()
    
    # Initial state
    state: GraphState = {
        'messages': [],
        'intent': 'greeting',
        'lead_data': {'name': None, 'email': None, 'platform': None},
        'awaiting_field': None,
        'knowledge_context': None
    }
    
    # Welcome message
    print("Agent: 👋 Hi! I'm the AutoStream AI assistant. I can help you learn about our automated video editing tools, pricing plans, and get you started with a subscription. How can I help you today?\n")
    
    while True:
        # Get user input
        user_input = input("You: ").strip()
        
        if user_input.lower() == 'quit':
            print("\nThank you for chatting with AutoStream AI! Goodbye! 👋")
            break
        
        if not user_input:
            continue
        
        # Add user message to state
        state['messages'].append(HumanMessage(content=user_input))
        
        # Process through graph
        result = agent.invoke(state)
        
        # Update state
        state = result
        
        # Display agent response
        if state['messages']:
            agent_response = state['messages'][-1].content
            print(f"\nAgent: {agent_response}\n")
    
    print("\n" + "=" * 60)
    print("Session Summary:")
    print(f"Intent: {state['intent']}")
    print(f"Lead Data: {state['lead_data']}")
    print("=" * 60)

if __name__ == "__main__":
    main()

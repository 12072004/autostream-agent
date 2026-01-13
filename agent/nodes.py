import re
from langchain_core.messages import HumanMessage, AIMessage
from agent.state import GraphState
from agent.tools import mock_lead_capture
from rag.retriever import KnowledgeRetriever
from utils.intent_classifier import IntentClassifier

# Initialize components
retriever = KnowledgeRetriever()
classifier = IntentClassifier()


def classify_intent_node(state: GraphState) -> GraphState:
    """
    Classify user intent from the latest message.
    """
    latest_message = state['messages'][-1].content
    intent = classifier.classify(latest_message)
    
    state['intent'] = intent
    return state


def handle_greeting_node(state: GraphState) -> GraphState:
    """
    Handle greeting intent.
    """
    response = "Hello! I'm here to help you learn about AutoStream's automated video editing tools. Would you like to hear about our pricing plans or features?"
    
    state['messages'].append(AIMessage(content=response))
    return state


def handle_knowledge_query_node(state: GraphState) -> GraphState:
    """
    Handle pricing/product inquiries using RAG.
    """
    latest_message = state['messages'][-1].content
    knowledge = retriever.retrieve(latest_message)
    
    state['knowledge_context'] = knowledge
    state['messages'].append(AIMessage(content=knowledge))
    return state


def initiate_lead_capture_node(state: GraphState) -> GraphState:
    """
    Start the lead capture process when high intent is detected.
    """
    response = "That's fantastic! I'm excited to get you started with AutoStream. Let me collect a few quick details to set up your account.\n\nFirst, what's your name?"
    
    state['lead_data'] = {'name': None, 'email': None, 'platform': None}
    state['awaiting_field'] = 'name'
    state['messages'].append(AIMessage(content=response))
    return state


def collect_lead_info_node(state: GraphState) -> GraphState:
    """
    Collect lead information sequentially (name -> email -> platform).
    """
    latest_message = state['messages'][-1].content
    current_field = state['awaiting_field']
    
    if current_field == 'name':
        # Simple validation: not an email, reasonable length
        if '@' not in latest_message and len(latest_message.strip()) > 0:
            state['lead_data']['name'] = latest_message.strip()
            state['awaiting_field'] = 'email'
            response = f"Great to meet you, {state['lead_data']['name']}! What's your email address?"
        else:
            response = "I'd love to help you get started! First, what's your name?"
    
    elif current_field == 'email':
        # Extract email using regex
        email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        email_match = re.search(email_pattern, latest_message)
        
        if email_match:
            state['lead_data']['email'] = email_match.group(0)
            state['awaiting_field'] = 'platform'
            response = "Perfect! Which platform do you primarily create content for? (YouTube, Instagram, TikTok, etc.)"
        else:
            response = "I didn't catch a valid email address. Could you share your email?"
    
    elif current_field == 'platform':
        # Accept platform from message or extract known platforms
        platforms = ['youtube', 'instagram', 'tiktok', 'twitter', 'facebook', 'twitch', 'linkedin']
        platform_found = None
        
        for platform in platforms:
            if platform in latest_message.lower():
                platform_found = platform.capitalize()
                break
        
        # If no known platform, accept whatever they typed
        state['lead_data']['platform'] = platform_found or latest_message.strip()
        state['awaiting_field'] = None  # Done collecting
    
    state['messages'].append(AIMessage(content=response))
    return state


def execute_lead_capture_node(state: GraphState) -> GraphState:
    """
    Execute the lead capture tool once all information is collected.
    """
    lead_data = state['lead_data']
    
    # Validate all fields are collected
    if all([lead_data['name'], lead_data['email'], lead_data['platform']]):
        # Call the mock tool
        result = mock_lead_capture(
            name=lead_data['name'],
            email=lead_data['email'],
            platform=lead_data['platform']
        )
        
        response = f"""🎉 Awesome! I've got you all set up, {lead_data['name']}!

Your 7-day free trial for the Pro plan is ready. You'll receive a confirmation email at {lead_data['email']} with your login credentials and next steps.

Welcome to AutoStream! Your {lead_data['platform']} content is about to get a serious upgrade. 🚀"""
        
        state['messages'].append(AIMessage(content=response))
    
    return state


def route_by_intent(state: GraphState) -> str:
    """
    Route to appropriate node based on intent.
    """
    intent = state['intent']
    
    if intent == 'greeting':
        return 'greeting'
    elif intent in ['pricing_inquiry', 'product_inquiry']:
        return 'knowledge'
    elif intent == 'high_intent':
        return 'high_intent'
    else:
        return 'knowledge'  # Default to knowledge query


def route_lead_collection(state: GraphState) -> str:
    """
    Route based on lead collection status.
    """
    if state['awaiting_field'] is None:
        # All fields collected, execute capture
        return 'execute_capture'
    else:
        # Still collecting info
        return 'collect_more'
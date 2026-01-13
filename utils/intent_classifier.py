from typing import Literal, Optional

IntentType = Literal['greeting', 'pricing_inquiry', 'product_inquiry', 'high_intent', 'general']

class IntentClassifier:
    """
    Rule-based intent classifier.
    In production, use a fine-tuned model or few-shot prompting.
    """
    
    HIGH_INTENT_KEYWORDS = [
        'want to try', 'sign up', 'get started', 'subscribe', 
        'buy', 'purchase', 'interested in', 'ready to', 
        'want the', 'i need', 'sounds good', "i'll take",
        'let me try', 'sign me up'
    ]
    
    PRICING_KEYWORDS = [
        'price', 'pricing', 'cost', 'how much', 'plan', 
        'subscription', 'fee', 'payment', 'charge'
    ]
    
    FEATURE_KEYWORDS = [
        'feature', 'what does', 'can it', 'does it', 
        'capability', 'how does', 'what can', 'able to'
    ]
    
    GREETING_KEYWORDS = [
        'hi', 'hello', 'hey', 'good morning', 'good afternoon',
        'good evening', 'greetings', 'howdy'
    ]
    
    @classmethod
    def classify(cls, message: str, conversation_context: Optional[list[str]] = None) -> IntentType:
        """
        Classify user intent based on message content.
        
        Args:
            message: User's message
            conversation_context: Previous messages for context
            
        Returns:
            Intent type
        """
        msg_lower = message.lower()
        
        # High intent has highest priority
        if any(keyword in msg_lower for keyword in cls.HIGH_INTENT_KEYWORDS):
            return 'high_intent'
        
        # Check other intents
        if any(keyword in msg_lower for keyword in cls.PRICING_KEYWORDS):
            return 'pricing_inquiry'
        
        if any(keyword in msg_lower for keyword in cls.FEATURE_KEYWORDS):
            return 'product_inquiry'
        
        if any(keyword in msg_lower for keyword in cls.GREETING_KEYWORDS):
            return 'greeting'
        
        return 'general'


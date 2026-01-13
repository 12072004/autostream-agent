import json
from pathlib import Path

class KnowledgeRetriever:
    """
    Simple RAG implementation using keyword matching and semantic search.
    In production, use FAISS/Pinecone with embeddings.
    """
    
    def __init__(self, knowledge_base_path: str = "rag/knowledge_base.json"):
        with open(knowledge_base_path, 'r') as f:
            self.kb = json.load(f)
    
    def retrieve(self, query: str) -> str:
        """
        Retrieve relevant information from knowledge base.
        
        Args:
            query: User's question
            
        Returns:
            Formatted string with relevant information
        """
        query_lower = query.lower()
        
        # Pricing queries
        if any(keyword in query_lower for keyword in ['price', 'pricing', 'cost', 'plan', 'how much']):
            return self._format_pricing()
        
        # Feature queries
        if any(keyword in query_lower for keyword in ['feature', 'capability', 'what can', 'does it']):
            return self._format_features()
        
        # Policy queries
        if any(keyword in query_lower for keyword in ['refund', 'cancel', 'policy', 'support']):
            return self._format_policies()
        
        # AI/Caption specific
        if 'caption' in query_lower or 'ai' in query_lower:
            return self._format_ai_features()
        
        # Default: return overview
        return self._format_overview()
    
    def _format_pricing(self) -> str:
        """Format pricing information"""
        basic = self.kb['pricing']['basic']
        pro = self.kb['pricing']['pro']
        
        return f"""We offer two pricing plans:

**Basic Plan** - ${basic['price']}/month
• {basic['videos_per_month']} videos per month
• {basic['resolution']} resolution
• {', '.join(basic['features'][:2])}

**Pro Plan** - ${pro['price']}/month
• {pro['videos_per_month']} videos
• {pro['resolution']} resolution
• {', '.join(pro['features'][:3])}

Both plans include a {self.kb['policies']['trial']}. Which plan interests you?"""
    
    def _format_features(self) -> str:
        """Format feature information"""
        return f"""AutoStream offers powerful features:

• Smart Editing: {self.kb['features']['auto_editing']['description']}
• AI Captions: {self.kb['features']['ai_captions']['description']} (Pro plan)
• Templates: {self.kb['features']['templates']['description']}
• Export: {self.kb['features']['export']['description']}

Would you like to know more about our pricing?"""
    
    def _format_policies(self) -> str:
        """Format policy information"""
        policies = self.kb['policies']
        return f"""Our policies include:

• Refunds: {policies['refund']}
• Trial: {policies['trial']}
• Support: {policies['support_pro']}
• Cancellation: {policies['cancellation']}

Do you have any specific questions?"""
    
    def _format_ai_features(self) -> str:
        """Format AI-specific features"""
        return f"""Our AI-powered features include:

• {self.kb['features']['ai_captions']['description']}
• {self.kb['features']['auto_editing']['description']}

These features are available on our Pro plan (${self.kb['pricing']['pro']['price']}/month)."""
    
    def _format_overview(self) -> str:
        """Format general overview"""
        return f"""{self.kb['company_info']['name']} - {self.kb['company_info']['description']}

Perfect for {self.kb['company_info']['target_audience']}.

I can help you with:
• Pricing and plans
• Features and capabilities
• Getting started

What would you like to know?"""
from datetime import datetime

def mock_lead_capture(name: str, email: str, platform: str) -> dict:
    """
    Mock API function for lead capture.
    
    In production, this would:
    1. Call a CRM API (Salesforce, HubSpot, etc.)
    2. Send confirmation email
    3. Trigger onboarding workflow
    
    Args:
        name: Lead's full name
        email: Lead's email address
        platform: Content creation platform (YouTube, Instagram, etc.)
    
    Returns:
        Dictionary with success status and lead ID
    """
    print(f"✅ Lead captured successfully: {name}, {email}, {platform}")
    
    return {
        "success": True,
        "lead_id": f"LEAD-{abs(hash(email)) % 10000:04d}",
        "timestamp": datetime.now().isoformat(),
        "name": name,
        "email": email,
        "platform": platform
    }

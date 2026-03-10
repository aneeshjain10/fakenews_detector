"""
Cross-Media Verification Module
Text aur Image ke beech consistency check karta hai
"""

from datetime import datetime

# ============================================================
# REAL IMPLEMENTATION ke liye uncomment karo:
# import requests
# from PIL import Image
# import clip  # OpenAI CLIP model
# import torch
# from transformers import pipeline
# ============================================================

def download_image(image_url: str) -> str:
    """
    URL se image download karta hai
    
    REAL IMPLEMENTATION:
    import requests
    response = requests.get(image_url, timeout=10)
    filepath = f"static/uploads/temp_{hash(image_url)}.jpg"
    with open(filepath, 'wb') as f:
        f.write(response.content)
    return filepath
    """
    return f"temp_image_{hash(image_url) % 10000}.jpg"

def check_image_text_consistency(text: str, image_path: str) -> dict:
    """
    CLIP model se text-image similarity check karta hai
    
    REAL IMPLEMENTATION (OpenAI CLIP):
    import clip
    model, preprocess = clip.load("ViT-B/32")
    
    image = preprocess(Image.open(image_path)).unsqueeze(0)
    text_tokens = clip.tokenize([text[:77]])  # CLIP max 77 tokens
    
    with torch.no_grad():
        image_features = model.encode_image(image)
        text_features = model.encode_text(text_tokens)
        
        similarity = torch.cosine_similarity(image_features, text_features)
    
    return {'similarity_score': similarity.item()}
    """
    
    # Demo simulation
    # Real mein actual CLIP similarity use karo
    similarity = 0.45  # Demo value
    
    return {
        'similarity_score': similarity,
        'interpretation': 'Medium consistency' if similarity > 0.3 else 'Low consistency'
    }

def reverse_image_search(image_path: str) -> dict:
    """
    Reverse image search - pata lagao image kahan se hai
    
    REAL IMPLEMENTATION:
    - Google Vision API use karo
    - TinEye API use karo
    - Or SerpAPI (Google Reverse Image Search)
    
    import serpapi
    params = {
        "engine": "google_reverse_image",
        "image_path": image_path,
        "api_key": "YOUR_API_KEY"
    }
    results = serpapi.search(params)
    """
    
    return {
        'matches_found': 0,
        'original_source': 'Not found',
        'earliest_appearance': 'Unknown',
        'other_contexts': [],
        'note': 'Reverse image search ke liye Google Vision API ya SerpAPI configure karo'
    }

def check_date_consistency(text: str, image_path: str) -> dict:
    """
    Text mein mentioned date aur image creation date compare karta hai
    """
    
    # Extract dates from text (simplified)
    date_keywords = ['January', 'February', 'March', 'April', 'May', 'June',
                     'July', 'August', 'September', 'October', 'November', 'December',
                     '2020', '2021', '2022', '2023', '2024', '2025']
    
    found_dates = [kw for kw in date_keywords if kw in text]
    
    return {
        'dates_in_text': found_dates,
        'image_date': 'Not available (EXIF missing)',
        'consistent': None,
        'note': 'Date consistency check ke liye EXIF data aur NLP date extraction use karo'
    }

def cross_media_check(text: str, image_url: str) -> dict:
    """Main function - text aur image ki cross verification karta hai"""
    
    # Download image
    image_path = download_image(image_url)
    
    # Text-Image Consistency (CLIP)
    consistency = check_image_text_consistency(text, image_path)
    
    # Reverse Image Search
    reverse_search = reverse_image_search(image_path)
    
    # Date Consistency
    date_check = check_date_consistency(text, image_path)
    
    # Overall Score
    consistency_score = consistency['similarity_score']
    
    flags = []
    
    if consistency_score < 0.3:
        flags.append("⚠️ Text aur image ka content match nahi karta")
    
    if reverse_search['matches_found'] > 0:
        flags.append(f"⚠️ Image pehle bhi use ho chuki hai: {reverse_search['original_source']}")
    
    if date_check['consistent'] == False:
        flags.append("⚠️ Image ki date text se match nahi karti")
    
    # Verdict
    if consistency_score < 0.2 or len(flags) >= 2:
        verdict = 'MISLEADING CONTENT'
        verdict_color = 'danger'
    elif consistency_score < 0.4 or len(flags) == 1:
        verdict = 'POSSIBLY MISLEADING'
        verdict_color = 'warning'
    else:
        verdict = 'CONTENT CONSISTENT'
        verdict_color = 'success'
    
    return {
        'status': 'success',
        'type': 'cross_media_analysis',
        'verdict': verdict,
        'verdict_color': verdict_color,
        'text_image_similarity': f"{consistency_score * 100:.1f}%",
        'reverse_search': reverse_search,
        'date_analysis': date_check,
        'flags': flags,
        'model_used': 'OpenAI CLIP + Reverse Image Search (Demo Mode)',
        'analyzed_at': str(datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
    }

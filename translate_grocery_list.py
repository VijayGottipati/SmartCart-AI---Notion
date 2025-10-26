import requests
import json
import re

def translate_spanish_to_english():
    # DeepL API configuration
    api_key = "YOUR_DEEPL_API_KEY_HERE"
    url = "https://api-free.deepl.com/v2/translate"
    
    # Read Spanish grocery list
    with open('lista_compras_espanol.txt', 'r', encoding='utf-8') as file:
        spanish_text = file.read()
    
    # Prepare translation request
    headers = {
        'Authorization': f'DeepL-Auth-Key {api_key}',
        'Content-Type': 'application/x-www-form-urlencoded',
    }
    
    data = {
        'text': spanish_text,
        'source_lang': 'ES',
        'target_lang': 'EN'
    }
    
    try:
        # Make translation request
        response = requests.post(url, headers=headers, data=data)
        response.raise_for_status()
        
        # Extract translated text
        result = response.json()
        translated_text = result['translations'][0]['text']
        
        # Save translated text to file
        with open('grocery_list_english.txt', 'w', encoding='utf-8') as file:
            file.write(translated_text)
        
        print("Translation successful!")
        print("Spanish list translated to English and saved to 'grocery_list_english.txt'")
        
        # Extract just the items for the shopping script
        extract_items_for_shopping(translated_text)
        
    except requests.exceptions.RequestException as e:
        print(f"Translation failed: {e}")

def translate_with_deepl(text):
    """Translate text using DeepL API"""
    # DeepL API configuration
    api_key = "YOUR_DEEPL_API_KEY_HERE"
    url = "https://api-free.deepl.com/v2/translate"
    
    # Prepare translation request
    headers = {
        'Authorization': f'DeepL-Auth-Key {api_key}',
        'Content-Type': 'application/x-www-form-urlencoded',
    }
    
    data = {
        'text': text,
        'source_lang': 'ES',
        'target_lang': 'EN'
    }
    
    try:
        # Make translation request
        response = requests.post(url, headers=headers, data=data)
        response.raise_for_status()
        
        # Extract translated text
        result = response.json()
        translated_text = result['translations'][0]['text']
        
        print("DeepL translation successful!")
        return translated_text
        
    except requests.exceptions.RequestException as e:
        print(f"DeepL translation failed: {e}")
        return text  # Return original text if translation fails

def extract_items_for_shopping(translated_text):
    """Extract grocery items from translated text for the shopping script"""
    lines = translated_text.split('\n')
    items = []
    
    for line in lines:
        if line.strip() and not line.startswith('Shopping List') and not line.startswith('Grocery'):
            # Extract item name (remove numbers and quantities)
            item = line.strip()
            if '. ' in item:
                item = item.split('. ', 1)[1]  # Remove numbering
            if ' - ' in item:
                item = item.split(' - ')[0]  # Remove quantity
            if item and item not in ['', ' ']:
                items.append(item.strip())
    
    # Save items for shopping script
    with open('shopping_items.txt', 'w', encoding='utf-8') as file:
        for item in items:
            file.write(item + '\n')
    
    print(f"Extracted {len(items)} items for shopping:")
    for item in items:
        print(f"- {item}")

def extract_grocery_items_with_quantities(translated_text):
    """Extract grocery items WITH quantities from translated text"""
    lines = translated_text.split('\n')
    items = []
    
    for line in lines:
        if line.strip() and not line.startswith('Shopping List') and not line.startswith('Grocery'):
            # Keep the full item description with quantities
            item = line.strip()
            if '. ' in item:
                item = item.split('. ', 1)[1]  # Remove numbering but keep quantity
            if item and item not in ['', ' ']:
                items.append(item.strip())
    
    print(f"Extracted {len(items)} items with quantities:")
    for item in items:
        print(f"- {item}")
    
    return items

def detect_language_simple(text: str) -> str:
    """Simple language detection based on common words"""
    text_lower = text.lower()
    
    # Spanish indicators - expanded list
    spanish_words = [
        'leche', 'huevos', 'pan', 'carne', 'pescado', 'frutas', 'verduras', 
        'y', 'de', 'la', 'el', 'un', 'una', 'con', 'para', 'del', 'las', 'los',
        'plátano', 'plátanos', 'coco', 'cocos', 'manzana', 'manzanas',
        'tomate', 'tomates', 'cebolla', 'cebollas', 'papa', 'papas',
        'queso', 'yogur', 'arroz', 'pasta', 'aceite', 'sal', 'azúcar',
        'agua', 'café', 'té', 'jugo', 'vino', 'cerveza', 'pan', 'harina',
        'pollo', 'cerdo', 'ternera', 'jamón', 'bacon', 'tocino',
        'naranja', 'naranjas', 'limón', 'limones', 'uva', 'uvas',
        'fresa', 'fresas', 'piña', 'piñas', 'mango', 'mangos',
        'zanahoria', 'zanahorias', 'lechuga', 'espinaca', 'espinacas',
        'brócoli', 'coliflor', 'pepino', 'pepinos', 'pimiento', 'pimientos',
        'ajo', 'ajos', 'champiñón', 'champiñones', 'seta', 'setas'
    ]
    spanish_count = sum(1 for word in spanish_words if word in text_lower)
    
    if spanish_count > 2:
        return "es"
    else:
        return "en"  # Default to English

def extract_google_docs_content(doc_url: str) -> dict:
    """Extract content from Google Docs URL"""
    try:
        print(f"Fetching content from: {doc_url}")
        
        # Convert Google Docs URL to export format
        if '/document/d/' in doc_url:
            # Extract document ID
            doc_id = doc_url.split('/document/d/')[1].split('/')[0]
            export_url = f"https://docs.google.com/document/d/{doc_id}/export?format=txt"
        else:
            return {"success": False, "error": "Invalid Google Docs URL format"}
        
        print(f"Export URL: {export_url}")
        
        # Fetch the content
        response = requests.get(export_url, timeout=30)
        
        if response.status_code == 200:
            content = response.text
            print(f"Successfully fetched {len(content)} characters")
            return {"success": True, "content": content}
        else:
            return {"success": False, "error": f"HTTP {response.status_code}"}
            
    except Exception as e:
        return {"success": False, "error": str(e)}

if __name__ == "__main__":
    translate_spanish_to_english()

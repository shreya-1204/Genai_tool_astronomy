from flask import Flask, render_template, request, jsonify, send_file
import google.generativeai as genai
import os
import base64
import io
import uuid
import requests
import json
from flask_cors import CORS
from PIL import Image

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Configure Gemini API
GEMINI_API_KEY = "AIzaSyCa5Xtco7Plwmsa2Cajp6l4lmttwxcuaLI"
genai.configure(api_key=GEMINI_API_KEY)

# Initialize the Gemini models
text_model = genai.GenerativeModel('gemini-1.5-flash')

# For image generation, we'll use a different approach
# Note: Gemini currently focuses on text generation. For images, we'll create 
# detailed descriptions that can be used with image generation services

def generate_image_from_prompt(prompt):
    """Generate an image using a free AI image generation service"""
    try:
        # Using Pollinations AI - a free image generation service
        # Clean the prompt for URL
        clean_prompt = prompt.replace(' ', '%20').replace('\n', '%20')
        
        # Pollinations API endpoint
        image_url = f"https://image.pollinations.ai/prompt/{clean_prompt}?width=800&height=600&seed=42"
        
        # Download the image
        response = requests.get(image_url, timeout=30)
        
        if response.status_code == 200:
            # Save the image temporarily
            image_id = str(uuid.uuid4())
            image_path = f"static/generated_images/{image_id}.jpg"
            
            # Create directory if it doesn't exist
            os.makedirs("static/generated_images", exist_ok=True)
            
            with open(image_path, 'wb') as f:
                f.write(response.content)
            
            return {
                'success': True,
                'image_path': image_path,
                'image_url': f"/static/generated_images/{image_id}.jpg"
            }
        else:
            return {'success': False, 'error': 'Failed to generate image'}
            
    except Exception as e:
        print(f"Image generation error: {str(e)}")
        return {'success': False, 'error': str(e)}

@app.route('/')
def home():
    """Render the main page"""
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_sky():
    """Generate astronomy sky simulation based on user prompt"""
    try:
        # Get the prompt from the request
        data = request.get_json()
        user_prompt = data.get('prompt', '').strip()
        generate_image = data.get('generateImage', False)
        
        if not user_prompt:
            return jsonify({'error': 'Please enter a prompt'}), 400
        
        # Create a detailed astronomy-focused prompt for text
        enhanced_text_prompt = f"""
        You are an expert astronomer and sky simulation specialist. Based on the following user request, 
        create a detailed and scientifically accurate description of an astronomy sky simulation:
        
        User Request: {user_prompt}
        
        Please provide:
        1. A vivid description of what would be visible in the sky
        2. Specific celestial objects (stars, planets, constellations, etc.)
        3. Time of observation and location details if relevant
        4. Any interesting astronomical phenomena
        5. Educational information about the objects mentioned
        
        Make the response engaging, educational, and suitable for astronomy enthusiasts.
        Format the response in a clear, structured way with sections.
        """
        
        # Generate text content using Gemini
        text_response = text_model.generate_content(enhanced_text_prompt)
        
        result = {
            'success': True,
            'result': text_response.text if text_response.text else 'Failed to generate description',
            'prompt': user_prompt
        }
        
        # If image generation is requested, generate actual image
        if generate_image:
            # Create a concise image prompt for the AI
            image_prompt = f"Beautiful astronomy night sky scene: {user_prompt}, stars, cosmic, realistic, high quality, 4k"
            
            # Generate actual image
            image_result = generate_image_from_prompt(image_prompt)
            
            if image_result['success']:
                result['imageUrl'] = image_result['image_url']
                result['hasImage'] = True
                result['imagePrompt'] = image_prompt
            else:
                result['imageError'] = image_result['error']
                result['hasImage'] = False
                # Still provide the text prompt as fallback
                detailed_prompt = f"""A beautiful night sky scene showing: {user_prompt}. 
                Include stars, cosmic elements, realistic astronomical features, dark sky, celestial objects, 
                professional astronomy photography style, high quality, 4k resolution."""
                result['imagePrompt'] = detailed_prompt
        
        return jsonify(result)
            
    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500
        print(f"Error: {str(e)}")
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'message': 'Astronomy Sky Simulation API is running'})

if __name__ == '__main__':
    print("Starting Generative AI Astronomy Sky Simulation Server...")
    print("Navigate to http://localhost:5000 to access the application")
    app.run(debug=True, host='0.0.0.0', port=5000)

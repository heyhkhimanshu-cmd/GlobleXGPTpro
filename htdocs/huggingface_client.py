import requests
import os
import base64

class HuggingFaceClient:
    def __init__(self, api_key, model=None):
        self.api_key = api_key
        # Default to a popular model, can be changed
        self.model = model or "stabilityai/stable-diffusion-3.5-large" 
        self.api_url = f"https://router.huggingface.co/hf-inference/models/{self.model}"

    def generate_image(self, prompt):
        """Generates an image from a prompt and returns the base64 data."""
        headers = {
            "Authorization": f"Bearer {self.api_key}"
        }

        payload = {
            "inputs": prompt,
        }

        try:
            response = requests.post(self.api_url, headers=headers, json=payload)
            response.raise_for_status()
            
            # Hugging Face returns the raw image bytes
            image_bytes = response.content
            
            # Convert to base64
            base64_image = base64.b64encode(image_bytes).decode('utf-8')
            return f"data:image/jpeg;base64,{base64_image}"

        except Exception as e:
            print(f"Error in HuggingFace response: {e}")
            try:
                if hasattr(e, 'response') and e.response is not None:
                    print(f"API Error Details: {e.response.text}")
            except:
                pass
            return None

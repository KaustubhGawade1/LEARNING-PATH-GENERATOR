import requests
from config.credentials import GEMINI_API_KEY

def get_learning_path(goal, content):
    """Generate a learning path using Gemini AI API"""
    try:
        # Format content for better prompt
        content_summary = "\n".join([f"- {item.get('title', str(item))} ({item.get('type', 'content')})" for item in content[:10]])
        
        prompt = f"""Create a structured learning path for: {goal}

Based on the following available content:
{content_summary}

Please provide a step-by-step learning path with 5-8 clear, actionable steps. Each step should be concise and practical.

Format your response as a numbered list, with each step on a new line."""

        # Gemini API request - using the correct model and endpoint
        url = "https://generativelanguage.googleapis.com/v1/models/gemini-1.5-flash:generateContent"
        
        headers = {
            "Content-Type": "application/json"
        }
        
        data = {
            "contents": [
                {
                    "parts": [
                        {
                            "text": prompt
                        }
                    ]
                }
            ],
            "generationConfig": {
                "temperature": 0.7,
                "topK": 40,
                "topP": 0.95,
                "maxOutputTokens": 1024
            }
        }
        
        params = {
            "key": GEMINI_API_KEY
        }

        response = requests.post(
            url,
            headers=headers,
            json=data,
            params=params,
            timeout=30
        )

        if response.status_code == 200:
            result = response.json()
            try:
                text = result['candidates'][0]['content']['parts'][0]['text']
                # Clean up the response and split into steps
                lines = [line.strip() for line in text.split('\n') if line.strip()]
                # Filter out lines that don't look like steps
                steps = [line for line in lines if any(char.isdigit() for char in line[:3]) or line.startswith('-') or line.startswith('•')]
                return steps if steps else [text]  # Fallback to full text if no steps found
            except (KeyError, IndexError) as e:
                print(f"Error parsing Gemini response: {e}")
                print(f"Response: {result}")
                return ["Error parsing AI response. Please try again."]
        else:
            print(f"Gemini API error: {response.status_code}")
            print(f"Response: {response.text}")
            return [f"API Error: {response.status_code}. Please check your API key."]
            
    except requests.exceptions.RequestException as e:
        print(f"Request error: {e}")
        return ["Network error. Please check your internet connection."]
    except Exception as e:
        print(f"Unexpected error: {e}")
        return ["An unexpected error occurred. Please try again."]

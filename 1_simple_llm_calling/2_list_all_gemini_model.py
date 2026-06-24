from google import genai
from dotenv import load_dotenv
load_dotenv()

# Initialize the unified client
client = genai.Client()

# List available models
for model in client.models.list():
    print(model.name)
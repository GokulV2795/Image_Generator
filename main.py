from google import genai
from google.genai import types
from PIL import Image
from dotenv import load_dotenv
import io

load_dotenv()  # Load environment variables from a .env file
client = genai.Client()

# Generate an image from a text prompt
response = client.models.generate_content(
    model="gemini-2.5-flash-image",
    contents="A photorealistic close-up portrait of an elderly Japanese ceramicist with deep, sun-etched wrinkles and a warm, knowing smile. He is carefully inspecting a freshly glazed tea bowl. The setting is his rustic, sun-drenched workshop with pottery wheels and shelves of clay pots in the background. The scene is illuminated by soft, golden hour light streaming through a window, highlighting the fine texture of the clay and the fabric of his apron. Captured with an 85mm portrait lens, resulting in a soft, blurred background (bokeh). The overall mood is serene and masterful.",
)

image_parts = [
    part.inline_data.data
    for part in response.parts
    if part.inline_data
]
if image_parts:
    for image_data in image_parts:
        image = Image.open(io.BytesIO(image_data))
        image.save('photorealistic_example.png')
        image.show()
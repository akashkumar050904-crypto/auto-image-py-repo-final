# auto-image-py-repo-final

🔥 Project Title:

Auto Image Captioning for Social Media using Deep Learning & Flask

🧠 Project Objective:

To build a web application that automatically generates captions for uploaded images using a deep learning model, and overlays the caption onto the image. The system also stores image–caption pairs in a database.

🛠️ Tech Stack:
Layer	Technology
Frontend	HTML (via Jinja templates in Flask)
Backend	Python + Flask
Deep Learning Model	BLIP (Bootstrapping Language-Image Pretraining) from HuggingFace
Image Processing	Pillow (PIL)
Database	SQLite
Hosting Option	Localhost (or extend to cloud platforms)
📁 File Overview:
File Name	Purpose
app.py / project auto img.py	Main Flask server handling routes and user inputs
caption_model.py	Contains image caption generation and overlay logic
database.py	Handles storing captions in SQLite DB
captions.db	SQLite database storing image filename and captions

app.py and project auto img.py are identical—you can refer to app.py during the interview.

🧭 Step-by-Step Execution:
✅ Step 1: Model Setup

File: caption_model.py

Load BLIP model (Salesforce/blip-image-captioning-base) using Hugging Face Transformers.

Load PIL (Pillow) for image manipulation.

processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")


🔹 Why BLIP?
BLIP is a SOTA vision-language model that produces meaningful captions from raw image inputs using transformers.

🧠 Step 2: Generate Caption (Core AI)

Function: generate_caption(image_path)

Loads the image.

Preprocesses it using the BLIP processor.

Uses the model to generate a caption in natural language.

inputs = processor(raw_image, return_tensors="pt")
out = model.generate(**inputs)
caption = processor.decode(out[0], skip_special_tokens=True)

🖼️ Step 3: Overlay Caption on Image

Function: overlay_caption_on_image(image_path, caption)

Opens the original image.

Writes the caption onto it using PIL.ImageDraw with white text.

Saves the new image with _captioned.jpg suffix.

draw.text((10, 10), caption, (255, 255, 255), font=font)


✅ Result: The user sees a visually captioned image.

🗄️ Step 4: Store in Database

File: database.py

Function: insert_caption(filename, caption)

Creates SQLite table captions if not present.

Inserts filename and caption into the table.

c.execute("INSERT INTO captions (filename, caption) VALUES (?, ?)", (filename, caption))

🌐 Step 5: Flask Web App Logic

File: app.py or project auto img.py

🔁 / Route (GET)

Renders the HTML form (index.html) to upload image(s).

@app.route('/')
def index():
    return render_template('index.html')

📤 /upload Route (POST)

Accepts multiple image files.

For each:

Saves the file securely.

Generates caption using the model.

Stores in database.

Creates an image with overlaid caption.

Finally renders index.html with results.

uploaded_files = request.files.getlist('image')
for file in uploaded_files:
    file.save(filepath)
    caption = generate_caption(filepath)
    insert_caption(filename, caption)
    overlay_caption_on_image(filepath, caption)


✅ Response: Displays uploaded image, caption text, and captioned image.

🧪 Step 6: Running the Project

Start the Flask server:

python app.py


Open browser:
http://127.0.0.1:5000/

Upload image(s) → View AI-generated captions → See overlaid result.

🧩 Optional Enhancements to Mention:

In your interview, you can suggest the following:

Add user authentication (login/register).

Store uploaded files in cloud (e.g., AWS S3).

Use a frontend framework (React/Vue) for modern UI.

Export captions as downloadable text.

Add multilingual caption support (use MarianMT or M2M100).

f ML models
Reusability	Model logic and database logic are separated into modules for scalability
Real-World Use Case	Could automate captioning for influencers or businesses on social media

from flask import Flask, render_template, request
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
import os

app = Flask(__name__)

# Load trained CNN model
model = load_model("oral_cancer_model.keras")

# Upload folder
UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    # Get uploaded image
    uploaded_image = request.files["image"]

    # Save image
    image_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        uploaded_image.filename
    )

    uploaded_image.save(image_path)

    # Preprocess image
    img = image.load_img(
        image_path,
        target_size=(224, 224)
    )

    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = img_array / 255.0

    # Predict
    prediction = model.predict(img_array)

    score = prediction[0][0]

    # Classification
    if score < 0.5:
        result = "Potentially Cancerous"
        confidence = (1 - score) * 100
        risk = "High Risk"

        explanation = (
            "The AI detected visual patterns that differ from normal oral tissue. "
            "These findings may indicate suspicious lesions that require further "
            "clinical evaluation."
        )

        recommendation = (
            "Consult a dentist or oral medicine specialist for a detailed examination. "
            "This screening result is not a medical diagnosis."
       )

    else:
        result = "Normal"
        confidence = score * 100
        risk = "Low Risk"

        explanation = (
            "No significant suspicious visual patterns were detected in the uploaded image. "
            "The oral tissue appears similar to normal images learned by the AI model."
        )

        recommendation = (
            "Maintain good oral hygiene and continue regular dental check-ups every 6 months."
       )

    return render_template(
        "index.html",
        prediction=result,
        confidence=round(float(confidence), 2),
        risk=risk,
        explanation=explanation,
        recommendation=recommendation,
        image_path=image_path
    )    

if __name__ == "__main__":
    print("Starting Flask server...")
    app.run(debug=True)
from flask import Flask, request, jsonify
from flask_cors import CORS
import openai
import base64
import os
from gtts import gTTS
import io

app = Flask(__name__)
CORS(app)

# ✅ Your actual OpenAI key here (ensure it's valid)
openai.api_key = os.getenv("OPENAI_API_KEY") or "Your API"

@app.route("/chat", methods=["POST"])
def chat():
    try:
        if request.content_type.startswith('multipart/form-data'):
            image_file = request.files.get("image")
            question = request.form.get("question", "Describe this image")
            base64_image = base64.b64encode(image_file.read()).decode("utf-8")

            response = openai.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "user", "content": [
                        {"type": "text", "text": question},
                        {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}}
                    ]}
                ],
                max_tokens=500
            )

            answer = response.choices[0].message.content.strip()
            return jsonify({"answer": answer})

        else:
            data = request.get_json()
            question = data.get("question", "")
            from_mic = data.get("fromMic", False)

            response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
            {
                "role": "system",
                "content": "You are a helpful assistant for a polymer company answering queries about TPE, TPV, and related materials. Always format your responses clearly. If answering in bullet points, use a new line for each point (not inline)."
            },
            {"role": "user", "content": question}
        ]
        )

            answer = response.choices[0].message.content.strip()
            result = {"answer": answer}

            if from_mic:
                tts = gTTS(text=answer, lang="en")
                audio_io = io.BytesIO()
                tts.write_to_fp(audio_io)
                audio_io.seek(0)
                audio_base64 = base64.b64encode(audio_io.read()).decode("utf-8")
                result["audio"] = audio_base64

            return jsonify(result)

    except Exception as e:
        print("❌ Error:", str(e))
        return jsonify({"answer": "Sorry, something went wrong processing your request."}), 500

if __name__ == "__main__":
    app.run(debug=True)

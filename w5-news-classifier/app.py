import os
import joblib
import gradio as gr

model = joblib.load("model.pk1")
cv = joblib.load("cv.pk1")

def predict(headline):
    q = cv.transform([headline])
    pred = model.predict(q)[0]
    return str(pred)

iface = gr.Interface(fn=predict, inputs="text", outputs="text",
                     title="News Category Classifier")
iface.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 7860)))

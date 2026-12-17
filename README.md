# AN6001 — web apps

Small machine-learning web apps built for AN6001 (NTU MSc Business Analytics). Each folder is a separate app with its own requirements, deployed as its own Render web service.

| Folder | App | Live |
| --- | --- | --- |
| [`dbs-prediction/`](dbs-prediction/) | Flask app: enter a value and get a DBS prediction from a scikit-learn model (`dbs.pkl`) | https://two026-an6001a-1-6b5v.onrender.com |
| [`w5-news-classifier/`](w5-news-classifier/) | Week 5: news category classifier with a Gradio interface (`model.pk1`, `cv.pk1`); the notebook shows how the model was trained | https://an6001-w5-pw8c.onrender.com |

The apps run on Render's free tier, so the first visit after a while can take about a minute to wake up.

## Run locally

```bash
# DBS prediction (Flask)
cd dbs-prediction
pip install -r requirements.txt
gunicorn app:app        # or: python app.py

# News category classifier (Gradio)
cd w5-news-classifier
pip install -r requirements.txt
python app.py           # opens on http://localhost:7860
```

# CV Information Extractor

Extracts name, email, skills, experience and education from a CV using Mistral-Nemo.

## Architecture
- Backend: FastAPI on a Kaggle GPU, exposed through ngrok
- Frontend: Streamlit app running locally

## How to run
1. Run `kaggle-model-api.ipynb` on Kaggle (GPU T4 x2, Internet on, `NGROK_TOKEN` secret).
2. Copy the public link.
3. `pip install -r requirements.txt`
4. `streamlit run streamlit_app.py`
5. Paste the link in the sidebar and upload a CV.

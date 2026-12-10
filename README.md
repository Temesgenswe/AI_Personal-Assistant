# AI Personal Assistant

## Run on your computer
1. `pip install -r requirements.txt`
2. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and paste your Groq key.
3. `streamlit run app.py`

## Deploy on Streamlit Community Cloud
1. Create a key at https://console.groq.com/keys
2. Upload these files to a GitHub repository, including the `.streamlit/config.toml` file (it holds the colors). Never upload `secrets.toml`.
3. At https://share.streamlit.io choose to create an app, then select the repository, branch and `app.py`.
4. In Advanced settings, paste into Secrets: `GROQ_API_KEY = "your-key"`
5. Click Deploy.

## Before sharing the link
- With your key in Secrets, everyone who opens the app uses your Groq quota. Restrict who can view it, or leave Secrets empty so each user enters their own key.
- Profiles, tasks, documents and chats are lost when the session ends.

# ELIOS — Gemini Live voice robot

Elios is the new version of the animated robot project. The name is spelled E-L-I-O-S.
The original MiniBot website/service is not changed by these files.

## Files
- `index.html` — landscape-first animated face, Gemini Live browser connection, short welcome, and selected voice.
- `backend.py` — FastAPI server and short-lived Gemini credential endpoint.
- `requirements.txt` — Python dependencies.
- `.env.example` — template only; create your own private `.env`.

## 1. Run locally
1. Install Python 3.10 or newer.
2. Extract this project folder.
3. Copy `.env.example` and rename the copy to `.env`.
4. Put your own AI Studio key after `GEMINI_API_KEY=` in `.env`. Never upload `.env` to GitHub or send it to anyone.
5. Open Command Prompt in this folder and run:

   `python -m pip install -r requirements.txt`

6. Start locally:

   `python -m uvicorn backend:app --host 127.0.0.1 --port 8000`

7. Open `http://127.0.0.1:8000` in Chrome, tap Elios's face, and allow microphone access.
8. For the phone test, use HTTPS or localhost and enable Auto-rotate. Hold the phone horizontally.

## 2. Change Elios's voice
In `index.html`, find `voiceName: "Puck"` inside `speechConfig`.
Change only `"Puck"` to another supported voice name, keeping the quotation marks and spelling/capitalization exact.
Examples: `Leda` (youthful), `Puck` (upbeat), `Aoede` (breezy), `Sulafat` (warm), `Kore` (firm), `Zephyr` (bright).
The selected voice is configured for English (India) with `languageCode: "en-IN"`.
Voice availability depends on the selected Live model and current API support.

## 3. Create a NEW Render website without changing the old MiniBot
Recommended: create a separate GitHub repository for Elios, then create a separate Render Web Service from that repository. Do not edit the old MiniBot repository or service.

### A. Create a separate project folder
1. Make a new folder on your laptop named `elios`.
2. Put these files inside it: `index.html`, `backend.py`, `requirements.txt`, and `.env.example`.
3. Do NOT put `.env` in this folder for upload. Keep your private `.env` safely on your laptop.
4. Add a `.gitignore` file containing:

   `.env`

   `__pycache__/`

   `.venv/`

### B. Create a separate GitHub repository
1. Sign in to GitHub.
2. Click the `+` icon, then `New repository`.
3. Name it `elios` (or another available name).
4. Choose Private if you prefer, then create the repository.
5. Upload the four project files plus `.gitignore` to this NEW repository. Never upload `.env`.
6. Commit the upload.

### C. Create a separate Render Web Service
1. Sign in to Render and open the Dashboard.
2. Click `New` → `Web Service`.
3. Choose `Build and deploy from a Git repository`.
4. Connect GitHub if asked, then select the NEW `elios` repository.
5. Give the service the name `elios` (if available). This creates a separate address similar to `https://elios.onrender.com`; the exact name may need a variation if already taken.
6. Select the Python runtime if asked.
7. Set the Build Command to:

   `pip install -r requirements.txt`

8. Set the Start Command to:

   `uvicorn backend:app --host 0.0.0.0 --port $PORT`

9. Choose your desired Render plan. Check the current plan limits before selecting; do not enter payment details unless you intend to.
10. Open the Environment section / Environment Variables and add:
    - Key: `GEMINI_API_KEY`
    - Value: your private Google AI Studio API key
11. Save the environment variable and click `Create Web Service` / `Deploy Web Service`.
12. Wait for the first deployment to finish successfully.
13. Open the new `https://...onrender.com` address shown by Render and test Elios.
14. Your old MiniBot service remains separate and unchanged as long as you do not edit its repository or service settings.

### D. Later updates to Elios
When you change Elios in future, update the files in the NEW `elios` GitHub repository and commit the changes. Render will normally redeploy that separate service automatically.

## Important
- The website needs internet access for Gemini Live.
- Browser microphone access requires HTTPS or localhost.
- Keep `.env` and your API key private. Set the key in Render's Environment Variables, not in source code.
- Do not assume free-tier quotas or model availability are unlimited; check current Google AI Studio usage and pricing.
- The voice and model configuration in this project should be tested against the current Gemini Live API support before public exhibition use.

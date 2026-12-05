# Deploy for free on Streamlit Community Cloud (about 15 minutes)

You need a GitHub account and, optionally, a Gemini API key from Google AI Studio. The app also
works without the key (offline mode, identical labels).

## 1. Put the code on GitHub

1. Sign in at **github.com**. Click **+** (top right) → **New repository**.
2. Name it `capgemini-demand-radar`. Choose **Public**. Leave "Add a README" unticked. Click **Create repository**.
3. On the new repository page, click **uploading an existing file**.
4. Unzip `capgemini-demand-ai.zip` on your computer. Open the folder and drag **everything inside it** into the
   browser window. That covers `app.py`, `requirements.txt`, and the `engine`, `data`, `eval`, `tests` and `tools` folders.
   - The `.streamlit` folder is hidden on some computers. On a Mac, press **Cmd + Shift + .** in Finder to show it.
     On Windows, use **View → Show → Hidden items**. Upload `config.toml` and `secrets.toml.example` only.
   - **Never upload a file containing your real key.**
5. Click **Commit changes**.

## 2. Create the app

1. Go to **share.streamlit.io** and click **Continue with GitHub**. Approve access.
2. Click **Create app** (top right) → **Deploy a public app from GitHub**.
3. Fill in the form:
   - **Repository:** `<your-user>/capgemini-demand-radar`
   - **Branch:** `main`
   - **Main file path:** `app.py`
   - **App URL:** choose something short, e.g. `anushka-demand-radar`
4. Click **Advanced settings**:
   - **Python version:** 3.13 (the version the app was tested on; 3.12 also works)
   - **Secrets:** paste this line, with your key:
     ```
     GEMINI_API_KEY = "your-key-here"
     ```
   - Click **Save**.
5. Click **Deploy**. The first build takes 2 to 5 minutes.

## 3. Check it

- The sidebar should show **Gemini connected** with a model name. Without a key it shows **Offline mode**. That is fine.
- Open **Evaluation** → **Run evaluation**. The verdict should read **FREEZE for demo · strict accuracy 40/40**.
- Open **Test an idea** → **Trap: battery passport** → **Interpret and test**. Expect **Do not pursue, R4**.

## 4. Before the walkthrough

- Free apps sleep after about 12 hours without visitors. Open the link 10 minutes before the
  walkthrough; if you see "This app has gone to sleep", click **Yes, get this app back up!** and wait a minute.
- Keep the repository public but keep the key only in Secrets. To change the key later:
  **share.streamlit.io → your app → ⋮ → Settings → Secrets**.
- Any edit committed to GitHub redeploys the app automatically.

## Troubleshooting

| Symptom | Fix |
|---|---|
| Build fails while installing packages | Python can only be changed by deleting the app and deploying again with Python 3.13 selected |
| "Offline mode" although you set a key | Secrets must read exactly `GEMINI_API_KEY = "..."` (with quotes). Reboot the app |
| Gemini quota error (429) during a demo | Nothing to do: the app falls back to the offline interpreter and the labels stay the same |
| Text looks stale after a GitHub edit | ⋮ → **Reboot app** |

Data note: on Gemini's free tier Google may use prompts to improve its products. The app sends
only public facts and roles. Switch billing on for the key's Google Cloud project before anyone
uses it with client data, or before colleagues in the EEA use it.

# 🚀 Deployment Guide: Online Food Delivery Analytics Dashboard

This guide provides step-by-step instructions to deploy the **Online Food Delivery Analytics** dashboard to various cloud platforms and containerized environments.

---

## 🔺 Option 1: Deploy to Vercel

The project includes `vercel.json` configured for Vercel's Python runtime.

### Method A: Deploy via Vercel CLI (`npx vercel`)
1. Run Vercel CLI directly without global installation:
   ```bash
   npx vercel
   ```
2. Follow the prompts:
   - **Set up and deploy?** `Y`
   - **Which scope?** Choose your account
   - **Link to existing project?** `N`
   - **Project Name:** `food-delivery-analytics`
   - **In which directory is your code located?** `./`
3. Vercel will output a live production deployment link (e.g. `https://food-delivery-analytics.vercel.app`).

### Method B: Deploy via Vercel Dashboard & GitHub
1. Push your code to GitHub:
   ```bash
   git init
   git add .
   git commit -m "Initial commit for food delivery analytics dashboard"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/food-delivery-analytics.git
   git push -u origin main
   ```
2. Go to [vercel.com/new](https://vercel.com/new).
3. Import your GitHub repository `food-delivery-analytics`.
4. Click **Deploy**. Vercel will automatically detect `vercel.json` and `requirements.txt`.

---

## 🌟 Option 2: Deploy to Streamlit Community Cloud (Free & Recommended for Streamlit)

Streamlit Community Cloud is optimized for long-running WebSockets and interactive stateful Streamlit apps.

### Steps:
1. Push your repository to GitHub.
2. Visit [share.streamlit.io](https://share.streamlit.io) and log in with GitHub.
3. Click **"New app"**.
4. Select your repository (`food-delivery-analytics`), branch (`main`), and set Main file path to `app.py`.
5. Click **"Deploy!"**.

---

## 🐳 Option 3: Docker Container Deployment (AWS, Azure, GCP, DigitalOcean)

The project includes a production-ready `Dockerfile` and `.streamlit/config.toml`.

### Build & Run Container Locally:
```bash
# Build Docker image
docker build -t food-delivery-dashboard .

# Run Docker container
docker run -d -p 8501:8501 --name food_delivery_app food-delivery-dashboard
```
Access at: `http://localhost:8501`

---

## 🤗 Option 4: Deploy to Hugging Face Spaces

1. Create a free account on [huggingface.co](https://huggingface.co).
2. Click **"New Space"**.
3. Name your space (e.g. `food-delivery-bi`).
4. Select **Streamlit** or **Docker** as the SDK.
5. Upload or push your repository files (`app.py`, `data/`, `src/`, `requirements.txt`, `.streamlit/`).

---

## ☁️ Option 5: Deploy to Render / Railway

### Render.com:
1. Connect your GitHub repository to [Render.com](https://render.com).
2. Create a new **Web Service**.
3. Environment: `Python 3`.
4. Build Command: `pip install -r requirements.txt && python run_pipeline.py`
5. Start Command: `streamlit run app.py --server.port 10000 --server.address 0.0.0.0`

# Deployment Guide: Hosting Your Portfolio on Render

This guide will help you deploy your Flask portfolio website for **free** using [Render](https://render.com).

## Why Render?
- **Free Tier**: Generous free tier for web services.
- **Custom Domains**: You can use your own domain (e.g., `yourname.com`) even on the free tier.
- **Easy Setup**: Connects directly to your GitHub repository.

## Prerequisites
I have already prepared your project for deployment by:
1.  Adding `gunicorn` to `requirements.txt` (a production web server).
2.  Creating a `Procfile` (tells Render how to run your app).

## Step-by-Step Deployment

### 1. Push to GitHub
Ensure your latest code (including the new `Procfile` and updated `requirements.txt`) is pushed to your GitHub repository.

### 2. Create a Render Account
1.  Go to [dashboard.render.com](https://dashboard.render.com/).
2.  Sign up (you can use your GitHub account).

### 3. Create a New Web Service
1.  Click the **"New +"** button and select **"Web Service"**.
2.  Connect your GitHub account and select your **Portfolio** repository.
3.  Give your service a name (e.g., `zhekayur-portfolio`).
4.  **Region**: Choose the one closest to you (e.g., Frankfurt or Oregon).
5.  **Branch**: `main` (or `master`).
6.  **Root Directory**: Leave blank.
7.  **Runtime**: Python 3.
8.  **Build Command**: `pip install -r requirements.txt`
9.  **Start Command**: `gunicorn main:app`
10. **Instance Type**: Select **"Free"**.

### 4. Configure Environment Variables
You need to add your secrets so the app can access Google Sheets and Telegram.
Scroll down to the **"Environment Variables"** section and add the following keys and values (copy them from your local `.env` file):

| Key | Value |
| :--- | :--- |
| `TELEGRAM_BOT_TOKEN` | *Your Telegram Bot Token* |
| `TELEGRAM_CHAT_ID` | *Your Telegram Chat ID* |
| `SHEET_URL` | *Your Google Sheet URL* |
| `FLASK_ENV` | `production` |

### 5. Configure Google Credentials (Secret File)
Since `service_account.json` is a sensitive file, we don't commit it to GitHub. Instead, we use Render's "Secret Files" feature.

1.  In the Render dashboard for your service, go to the **"Environment"** tab (or scroll down if you are still creating it).
2.  Click **"Add Secret File"**.
3.  **Filename**: `service_account.json`
4.  **Content**: Open your local `service_account.json` file, copy the *entire* content, and paste it here.
5.  Click **"Save"**.

**Important**: Render mounts secret files at `/etc/secrets/`. You need to tell your app where to find it.
Add one more Environment Variable:
-   **Key**: `SERVICE_ACCOUNT_FILE`
-   **Value**: `/etc/secrets/service_account.json`

### 6. Deploy
Click **"Create Web Service"**. Render will start building your app. It may take a few minutes. Watch the logs for "Build successful" and "Deploying...".

Once finished, you will see a URL like `https://zhekayur-portfolio.onrender.com`. Click it to view your live site!

## Custom Domain (Optional)
If you want to use a custom domain (e.g., `zhekayur.com`):
1.  Buy a domain from a registrar like **Namecheap** or **Porkbun** (~$10/year).
2.  In Render, go to your service's **"Settings"** -> **"Custom Domains"**.
3.  Add your domain (e.g., `www.zhekayur.com`).
4.  Render will show you DNS records (CNAME/A records) to add in your domain registrar's dashboard.
5.  Once verified, Render automatically provisions a free SSL certificate (HTTPS) for you.

## Summary of Costs
- **Hosting**: $0/month (Render Free Tier)
- **Domain**: ~$10/year (Namecheap/Porkbun)
- **Total**: ~$10/year

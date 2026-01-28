# GitHub Setup & Streamlit Cloud Deployment Guide

## 🚀 Deploy Your Personal PowerBI Dashboard to Streamlit Cloud

Follow these steps to deploy your dashboard online for free!

---

## Part 1: Set Up GitHub Repository

### Step 1: Create GitHub Account (if you don't have one)
1. Go to [github.com](https://github.com)
2. Click "Sign up"
3. Follow the registration process

### Step 2: Create a New Repository

**Option A - Using GitHub Website:**

1. Go to [github.com/new](https://github.com/new)
2. Enter repository name: `personal-powerbi-dashboard`
3. Choose "Public" (required for free Streamlit Cloud)
4. Do NOT initialize with README (we'll add our own)
5. Click "Create repository"

**Option B - Using GitHub Desktop:**

1. Download [GitHub Desktop](https://desktop.github.com/)
2. Install and sign in
3. File → New Repository
4. Name: `personal-powerbi-dashboard`
5. Choose location on your computer
6. Click "Create Repository"

### Step 3: Prepare Your Files

Create a folder structure like this:
```
personal-powerbi-dashboard/
├── personal_powerbi.py
├── requirements.txt
├── README.md
├── .streamlit/
│   └── config.toml
├── .gitignore
└── config_template.py
```

**Important Files to Include:**
- ✅ `personal_powerbi.py` (main app)
- ✅ `requirements.txt` (dependencies)
- ✅ `README.md` (documentation)
- ✅ `.streamlit/config.toml` (Streamlit config)
- ✅ `.gitignore` (exclude sensitive files)

**Optional Files:**
- `generate_sample_data.py` (sample data generator)
- `start_dashboard.py` (local startup script)
- `DEPLOYMENT.md` (this guide)

### Step 4: Create Required Files

#### A. Create `.gitignore` file

Create a file named `.gitignore` in your project root:

```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environment
venv/
ENV/
env/

# Streamlit
.streamlit/secrets.toml

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Environment variables
.env
config.py

# Temporary files
*.log
temp.xlsx
```

#### B. Create `.streamlit/config.toml` file

Create a folder named `.streamlit` and inside it create `config.toml`:

```toml
[theme]
primaryColor = "#1f77b4"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"
font = "sans serif"

[server]
headless = true
port = 8501
enableCORS = false
enableXsrfProtection = true

[browser]
gatherUsageStats = false
```

### Step 5: Upload Files to GitHub

**Method A - Using GitHub Website:**

1. Go to your repository on GitHub
2. Click "Add file" → "Upload files"
3. Drag and drop all your files
4. Add commit message: "Initial commit - Personal PowerBI Dashboard"
5. Click "Commit changes"

**Method B - Using Git Command Line:**

```bash
# Navigate to your project folder
cd path/to/your/project

# Initialize git repository
git init

# Add all files
git add .

# Commit files
git commit -m "Initial commit - Personal PowerBI Dashboard"

# Add remote repository (replace USERNAME with your GitHub username)
git remote add origin https://github.com/USERNAME/personal-powerbi-dashboard.git

# Push to GitHub
git branch -M main
git push -u origin main
```

**Method C - Using GitHub Desktop:**

1. Open GitHub Desktop
2. File → Add Local Repository → Choose your project folder
3. Click "Publish repository"
4. Uncheck "Keep this code private" (Streamlit Cloud requires public repos for free tier)
5. Click "Publish Repository"

---

## Part 2: Deploy to Streamlit Community Cloud

### Step 1: Sign Up for Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click "Sign up"
3. Sign up with your GitHub account (recommended)
4. Authorize Streamlit to access your repositories

### Step 2: Deploy Your App

1. Click "New app" button
2. Fill in the deployment form:
   - **Repository**: Select `personal-powerbi-dashboard`
   - **Branch**: `main`
   - **Main file path**: `personal_powerbi.py`
3. Click "Deploy!"

### Step 3: Configure Secrets (for MongoDB credentials)

Since you shouldn't store MongoDB credentials in public code, use Streamlit Secrets:

1. In Streamlit Cloud dashboard, click on your app
2. Click "⚙️ Settings" → "Secrets"
3. Add your secrets in TOML format:

```toml
[mongodb]
connection_string = "mongodb+srv://username:password@cluster.mongodb.net/"
```

4. Click "Save"

### Step 4: Update Your Code to Use Secrets

Modify `personal_powerbi.py` to use Streamlit secrets:

```python
import streamlit as st

# At the top of your sidebar connection section, add:
# Check if secrets are available
if 'mongodb' in st.secrets:
    default_connection = st.secrets['mongodb']['connection_string']
else:
    default_connection = "mongodb://localhost:27017/"

mongo_url = st.text_input(
    "MongoDB Connection String",
    value=default_connection,  # Use secret as default
    type="password",
    help="Enter your MongoDB connection string"
)
```

---

## Part 3: Access Your Deployed Dashboard

After deployment completes (usually 2-5 minutes):

1. You'll get a URL like: `https://your-app-name.streamlit.app`
2. Share this URL with anyone!
3. The app is now live and accessible from anywhere

---

## Managing Your Deployment

### Update Your App

When you make changes:

**Method A - GitHub Website:**
1. Go to your repository
2. Click on the file you want to edit
3. Click the pencil icon (Edit)
4. Make changes
5. Commit changes
6. Streamlit Cloud auto-updates!

**Method B - Git Command Line:**
```bash
# Make your changes, then:
git add .
git commit -m "Updated dashboard features"
git push origin main
```

**Method C - GitHub Desktop:**
1. Make changes to your files
2. GitHub Desktop shows changes
3. Add commit message
4. Click "Commit to main"
5. Click "Push origin"

### Monitor Your App

In Streamlit Cloud dashboard:
- View logs: Click "Manage app" → "Logs"
- Restart app: Click "⚙️" → "Reboot app"
- View analytics: See usage stats
- Manage settings: Configure resources

### App Settings

**Resource limits (Free tier):**
- 1 GB RAM
- 1 CPU core
- 3 apps maximum
- Hibernates after 7 days of inactivity

**To keep app active:**
- Visit the app occasionally
- Upgrade to paid plan for always-on apps

---

## Troubleshooting

### Issue: "Module not found" error

**Solution**: Make sure `requirements.txt` is correct and in the repository root.

```
streamlit>=1.31.0
pandas>=2.0.0
plotly>=5.18.0
pymongo>=4.6.0
numpy>=1.24.0
openpyxl>=3.1.0
```

### Issue: "Repository not found"

**Solution**: 
- Make sure repository is public
- Reconnect GitHub account in Streamlit Cloud settings
- Check repository name is correct

### Issue: "Build failed"

**Solution**:
- Check logs in Streamlit Cloud
- Verify all files are uploaded
- Ensure no syntax errors in code
- Check requirements.txt format

### Issue: MongoDB connection fails in cloud

**Solution**:
- Use MongoDB Atlas (cloud database)
- Whitelist Streamlit Cloud IPs: `0.0.0.0/0` (in Atlas)
- Use connection string with correct credentials
- Store credentials in Streamlit Secrets

### Issue: App is slow or crashes

**Solution**:
- Reduce data limit in queries
- Optimize MongoDB queries
- Add loading indicators
- Consider pagination for large datasets

---

## Security Best Practices

### ✅ DO:
- Use Streamlit Secrets for credentials
- Use environment variables
- Keep `.gitignore` updated
- Use MongoDB Atlas with authentication
- Whitelist specific IPs when possible
- Use SSL/TLS connections

### ❌ DON'T:
- Commit passwords to GitHub
- Make repository private (won't deploy on free tier)
- Store API keys in code
- Share your secrets.toml file
- Use weak passwords

---

## Complete Deployment Checklist

- [ ] Created GitHub account
- [ ] Created public repository
- [ ] Added all required files:
  - [ ] `personal_powerbi.py`
  - [ ] `requirements.txt`
  - [ ] `README.md`
  - [ ] `.gitignore`
  - [ ] `.streamlit/config.toml`
- [ ] Pushed code to GitHub
- [ ] Signed up for Streamlit Cloud
- [ ] Connected GitHub account
- [ ] Deployed app from repository
- [ ] Added MongoDB credentials to Secrets
- [ ] Tested deployed app
- [ ] Shared app URL

---

## MongoDB Atlas Setup (Recommended for Cloud Deployment)

### Why MongoDB Atlas?
- Free tier available
- Cloud-based (accessible from anywhere)
- Works perfectly with Streamlit Cloud
- Built-in security

### Setup Steps:

1. **Sign up**: Go to [mongodb.com/cloud/atlas](https://www.mongodb.com/cloud/atlas)

2. **Create cluster**:
   - Choose "Free" tier (M0)
   - Select cloud provider (AWS recommended)
   - Choose region closest to you
   - Click "Create Cluster"

3. **Create database user**:
   - Go to "Database Access"
   - Click "Add New Database User"
   - Choose "Password" authentication
   - Create username and strong password
   - Set permissions to "Read and write to any database"
   - Click "Add User"

4. **Whitelist IP addresses**:
   - Go to "Network Access"
   - Click "Add IP Address"
   - Click "Allow Access from Anywhere" (0.0.0.0/0)
   - Click "Confirm"

5. **Get connection string**:
   - Go to "Database" → "Connect"
   - Choose "Connect your application"
   - Copy the connection string
   - Replace `<password>` with your actual password
   - Example: `mongodb+srv://myuser:mypass123@cluster0.xxxxx.mongodb.net/`

6. **Add to Streamlit Secrets**:
   - Paste this connection string in Streamlit Cloud Secrets

---

## Example Repository Structure

```
personal-powerbi-dashboard/
│
├── .streamlit/
│   └── config.toml                 # Streamlit configuration
│
├── personal_powerbi.py             # Main application file
├── requirements.txt                # Python dependencies
├── README.md                       # Project documentation
├── .gitignore                      # Git ignore rules
│
├── generate_sample_data.py         # Optional: Sample data generator
├── config_template.py              # Optional: Config template
└── DEPLOYMENT.md                   # Optional: This deployment guide
```

---

## Next Steps After Deployment

1. **Test your app**: Visit the Streamlit Cloud URL
2. **Connect to MongoDB**: Use your Atlas connection string
3. **Load sample data**: Use the data generator or your own data
4. **Customize**: Modify colors, add features
5. **Share**: Send the URL to colleagues or clients
6. **Monitor**: Check logs and analytics regularly

---

## Getting Help

### Resources:
- [Streamlit Documentation](https://docs.streamlit.io)
- [Streamlit Community Forum](https://discuss.streamlit.io)
- [GitHub Documentation](https://docs.github.com)
- [MongoDB Atlas Documentation](https://docs.atlas.mongodb.com)

### Common Support Channels:
- Streamlit Forum for app issues
- GitHub Issues for repository problems
- MongoDB Community for database questions

---

## 🎉 Congratulations!

Your Personal PowerBI Dashboard is now deployed and accessible from anywhere in the world!

**Your app URL**: `https://your-app-name.streamlit.app`

Share it with your team and start analyzing data together!

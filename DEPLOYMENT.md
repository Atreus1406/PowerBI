# Personal PowerBI Dashboard - Deployment Guide

## Quick Setup (5 minutes) ⚡

### Step 1: Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Generate Sample Data (Optional)
```bash
python generate_sample_data.py
```

### Step 3: Launch Dashboard
```bash
streamlit run personal_powerbi.py
```

Or use the quick start script:
```bash
python start_dashboard.py
```

The dashboard will automatically open in your browser at `http://localhost:8501`

---

## Detailed Setup Instructions

### Prerequisites

1. **Python 3.8+**
   - Download from [python.org](https://www.python.org/downloads/)
   - Verify: `python --version`

2. **MongoDB**
   - **Option A - Local**: [Download MongoDB Community](https://www.mongodb.com/try/download/community)
   - **Option B - Compass**: [Download MongoDB Compass](https://www.mongodb.com/try/download/compass)
   - **Option C - Atlas**: [Sign up for MongoDB Atlas](https://www.mongodb.com/cloud/atlas/register) (Free tier available)

3. **pip** (usually comes with Python)
   - Verify: `pip --version`

### Installation Steps

#### 1. Set Up Python Environment

**Create a virtual environment (recommended):**

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

**Verify installation:**
```bash
pip list
```

You should see:
- streamlit
- pandas
- plotly
- pymongo
- numpy
- openpyxl

#### 3. Set Up MongoDB

**Option A - Local MongoDB:**

1. Install MongoDB Community Edition
2. Start MongoDB service:
   - **Windows**: Starts automatically or use `net start MongoDB`
   - **macOS**: `brew services start mongodb-community`
   - **Linux**: `sudo systemctl start mongod`

3. Verify MongoDB is running:
   ```bash
   mongo --eval "db.version()"
   ```

**Option B - MongoDB Compass:**

1. Install MongoDB Compass
2. Open Compass and connect to `mongodb://localhost:27017/`
3. Note the connection string from the connection dialog

**Option C - MongoDB Atlas (Cloud):**

1. Create free account at [MongoDB Atlas](https://www.mongodb.com/cloud/atlas/register)
2. Create a cluster (free tier available)
3. Create database user with password
4. Whitelist your IP address (or use 0.0.0.0/0 for testing)
5. Get connection string from "Connect" button
6. Replace `<password>` with your actual password

#### 4. Generate Sample Data (Optional)

If you want to test with sample data:

```bash
python generate_sample_data.py
```

This creates a database called `powerbi_sample_data` with 4 collections:
- **sales**: 500 sales transaction records
- **users**: 300 user analytics records
- **inventory**: 150 inventory items
- **employees**: 100 employee records

#### 5. Launch the Dashboard

**Method 1 - Direct launch:**
```bash
streamlit run personal_powerbi.py
```

**Method 2 - Quick start script:**
```bash
python start_dashboard.py
```

The dashboard opens at: `http://localhost:8501`

---

## Configuration

### MongoDB Connection Strings

**Local MongoDB:**
```
mongodb://localhost:27017/
```

**With authentication:**
```
mongodb://username:password@localhost:27017/
```

**MongoDB Atlas:**
```
mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/
```

**With specific database:**
```
mongodb://localhost:27017/database_name
```

### Environment Variables (Optional)

Create a `.env` file:
```env
MONGODB_URI=mongodb://localhost:27017/
DEFAULT_DATABASE=your_database
DEFAULT_COLLECTION=your_collection
```

---

## Using the Dashboard

### 1. Connect to MongoDB

1. Open the dashboard in your browser
2. In the sidebar, enter your MongoDB connection string
3. Click "Connect to MongoDB"
4. Wait for success message

### 2. Select Data Source

1. Choose a database from the dropdown
2. Select a collection
3. (Optional) Enter a MongoDB query to filter data
4. Adjust the limit if needed
5. Click "Fetch Data"

### 3. Explore Visualizations

Navigate through the tabs:
- **Charts**: Bar, pie, histogram, box plots
- **Trends**: Time series analysis
- **Correlations**: Scatter plots and correlation matrices
- **Custom**: Build custom visualizations

### 4. Export Data

Click download buttons at the bottom to export as:
- CSV
- JSON
- Excel

---

## MongoDB Query Examples

### Basic Queries

**All documents:**
```json
{}
```

**Filter by field:**
```json
{"status": "active"}
```

**Multiple conditions:**
```json
{"status": "active", "age": {"$gt": 25}}
```

**Date range:**
```json
{"date": {"$gte": "2024-01-01", "$lte": "2024-12-31"}}
```

**Array contains:**
```json
{"tags": {"$in": ["urgent", "important"]}}
```

**OR condition:**
```json
{"$or": [{"status": "active"}, {"priority": "high"}]}
```

**Text search:**
```json
{"name": {"$regex": "John", "$options": "i"}}
```

---

## Deployment Options

### Local Network Access

To access from other devices on your network:

```bash
streamlit run personal_powerbi.py --server.address 0.0.0.0
```

Then access from other devices using: `http://YOUR_IP:8501`

### Production Deployment

#### Option 1: Streamlit Cloud

1. Push code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repository
4. Deploy!

#### Option 2: Docker

Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "personal_powerbi.py", "--server.address", "0.0.0.0"]
```

Build and run:
```bash
docker build -t powerbi-dashboard .
docker run -p 8501:8501 powerbi-dashboard
```

#### Option 3: Cloud Platforms

Deploy to:
- **Heroku**: Use buildpack for Streamlit
- **AWS EC2**: Install dependencies and run
- **Google Cloud Run**: Containerize and deploy
- **Azure App Service**: Deploy Python app

---

## Troubleshooting

### Common Issues

**Issue: "streamlit: command not found"**
```bash
pip install streamlit
# or
pip install --upgrade streamlit
```

**Issue: "No module named 'pymongo'"**
```bash
pip install pymongo
```

**Issue: MongoDB connection failed**
- Check if MongoDB is running
- Verify connection string
- Check firewall settings
- For Atlas: Whitelist your IP

**Issue: "Cannot connect to MongoDB"**
```bash
# Test MongoDB connection
mongo --eval "db.version()"

# Check if MongoDB service is running
# Windows: services.msc
# macOS: brew services list
# Linux: sudo systemctl status mongod
```

**Issue: Port 8501 already in use**
```bash
# Use different port
streamlit run personal_powerbi.py --server.port 8502
```

**Issue: Data not loading**
- Verify collection has documents
- Check query syntax
- Try `{}` for all documents
- Increase limit

### Performance Issues

**Slow loading:**
- Reduce data limit (start with 1000)
- Use specific MongoDB queries
- Add indexes to MongoDB collections
- Filter data at source

**Memory issues:**
- Limit fetched records
- Close and restart dashboard
- Check system resources

---

## Security Best Practices

### Development

- Use `.env` files for credentials
- Add `.env` to `.gitignore`
- Don't commit passwords to version control

### Production

- Use environment variables
- Enable MongoDB authentication
- Use SSL/TLS connections
- Implement user authentication
- Set up firewall rules
- Regular security updates
- Monitor access logs

---

## Maintenance

### Updating Dependencies

```bash
pip install --upgrade -r requirements.txt
```

### Backup MongoDB Data

```bash
mongodump --uri="mongodb://localhost:27017/database_name" --out=/backup/path
```

### Restore MongoDB Data

```bash
mongorestore --uri="mongodb://localhost:27017/" /backup/path
```

---

## Getting Help

### Resources

- [Streamlit Documentation](https://docs.streamlit.io)
- [MongoDB Documentation](https://docs.mongodb.com)
- [Plotly Documentation](https://plotly.com/python/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)

### Troubleshooting Checklist

- [ ] Python 3.8+ installed
- [ ] All dependencies installed
- [ ] MongoDB running
- [ ] Correct connection string
- [ ] Network connectivity
- [ ] Firewall allowing connections
- [ ] Sufficient memory/resources

---

## Next Steps

1. **Customize**: Modify colors, themes, and layouts
2. **Extend**: Add custom visualizations
3. **Integrate**: Connect to your own data sources
4. **Share**: Deploy to cloud for team access
5. **Automate**: Schedule data refreshes

---

**🎉 You're all set! Start exploring your data with Personal PowerBI Dashboard!**

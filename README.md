# Personal PowerBI Dashboard 📊

A comprehensive business intelligence dashboard built with Python, Streamlit, and MongoDB. This application provides PowerBI-like functionality for visualizing and analyzing data stored in MongoDB collections.

## Features 🚀

### Data Connection
- **MongoDB Integration**: Connect to MongoDB Compass, local MongoDB, or MongoDB Atlas
- **Multiple Databases**: Support for multiple databases and collections
- **Custom Queries**: Use MongoDB query syntax to filter data
- **Flexible Limits**: Control the amount of data loaded for performance

### Visualizations
- **Bar Charts**: Aggregate and visualize categorical data
- **Line Charts**: Track trends over time
- **Pie Charts**: Show distribution and proportions
- **Scatter Plots**: Explore relationships between variables
- **Histograms**: Analyze data distribution
- **Box Plots**: Identify outliers and quartiles
- **Correlation Matrices**: Discover relationships between numeric variables
- **Heatmaps**: Visualize patterns in multi-dimensional data

### Analysis Tools
- **KPI Metrics**: Key performance indicators at a glance
- **Data Quality Insights**: Check data types and missing values
- **Trend Analysis**: Time series aggregation (daily, weekly, monthly)
- **Correlation Analysis**: Statistical relationships between variables
- **Custom Visualizations**: Build your own charts

### Data Management
- **Interactive Filtering**: Search and filter data in real-time
- **Export Options**: Download data as CSV, JSON, or Excel
- **Raw Data View**: Inspect your data in table format
- **Auto-detection**: Intelligent column type detection

## Installation 💻

### Prerequisites
- Python 3.8 or higher
- MongoDB instance (local, Compass, or Atlas)
- pip (Python package manager)

### Step 1: Clone or Download Files
Save the following files in a directory:
- `personal_powerbi.py`
- `requirements.txt`

### Step 2: Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

## Usage 🎯

### Starting the Dashboard

1. **Run the application**:
```bash
streamlit run personal_powerbi.py
```

2. The dashboard will open in your default web browser at `http://localhost:8501`

### Connecting to MongoDB

#### Option 1: Local MongoDB
```
mongodb://localhost:27017/
```

#### Option 2: MongoDB Compass
If you're using MongoDB Compass, use the same connection string from Compass:
```
mongodb://localhost:27017/
```
Or with authentication:
```
mongodb://username:password@localhost:27017/
```

#### Option 3: MongoDB Atlas
Get your connection string from MongoDB Atlas:
```
mongodb+srv://<username>:<password>@cluster0.xxxxx.mongodb.net/
```

### Workflow

1. **Connect**: Enter your MongoDB connection string in the sidebar and click "Connect to MongoDB"

2. **Select Data Source**:
   - Choose a database from the dropdown
   - Select a collection to visualize

3. **Configure Query** (Optional):
   - Enter MongoDB query in JSON format
   - Adjust the limit for number of records
   - Examples:
     ```json
     {}  # Fetch all documents
     {"status": "active"}  # Filter by status
     {"age": {"$gt": 25}}  # Age greater than 25
     ```

4. **Fetch Data**: Click "Fetch Data" to load your data

5. **Explore Visualizations**:
   - **Charts Tab**: Standard visualizations (bar, pie, histogram, box)
   - **Trends Tab**: Time series analysis
   - **Correlations Tab**: Relationship analysis
   - **Custom Tab**: Build custom charts

6. **Export Data**: Download your data in CSV, JSON, or Excel format

## Examples 📚

### Example 1: Sales Dashboard

**Sample Data Structure**:
```json
{
  "date": "2024-01-15",
  "product": "Widget A",
  "quantity": 150,
  "revenue": 4500,
  "region": "North"
}
```

**Visualizations**:
- Bar chart: Revenue by Product
- Line chart: Daily Sales Trend
- Pie chart: Revenue Distribution by Region
- Scatter plot: Quantity vs Revenue

### Example 2: User Analytics

**Sample Data Structure**:
```json
{
  "user_id": "12345",
  "signup_date": "2024-01-01",
  "age": 28,
  "country": "USA",
  "subscription_type": "Premium",
  "sessions": 45
}
```

**Visualizations**:
- Histogram: Age Distribution
- Bar chart: Users by Country
- Pie chart: Subscription Types
- Line chart: Signups Over Time

### Example 3: Inventory Management

**Sample Data Structure**:
```json
{
  "item_id": "SKU-001",
  "category": "Electronics",
  "stock_level": 250,
  "reorder_point": 100,
  "last_updated": "2024-01-28"
}
```

**Visualizations**:
- Bar chart: Stock by Category
- Box plot: Stock Level Distribution
- Pie chart: Category Distribution

## MongoDB Query Examples 🔍

### Basic Queries

```json
// All documents
{}

// Filter by field
{"status": "active"}

// Multiple conditions
{"status": "active", "country": "USA"}

// Greater than
{"price": {"$gt": 100}}

// Less than or equal
{"quantity": {"$lte": 50}}

// Range query
{"age": {"$gte": 18, "$lte": 65}}

// OR condition
{"$or": [{"status": "active"}, {"status": "pending"}]}

// In array
{"category": {"$in": ["Electronics", "Computers"]}}

// Date range
{"date": {"$gte": "2024-01-01", "$lte": "2024-12-31"}}

// Regex pattern
{"name": {"$regex": "^Widget", "$options": "i"}}
```

## Tips & Best Practices 💡

### Performance
- Use appropriate limits for large datasets (start with 1000-5000 records)
- Use MongoDB queries to filter data before loading
- Close connections when switching databases

### Data Quality
- Check the "Data Quality Insights" section for missing values
- Verify data types are correctly detected
- Use the search feature to find specific records

### Visualizations
- Start with overview metrics (KPIs)
- Use appropriate chart types for your data
- Enable "Auto-detect Chart Types" for suggestions
- Use color coding in categorical visualizations

### MongoDB
- Test your queries in MongoDB Compass first
- Use indexes for better query performance
- Limit data fetching for initial exploration

## Troubleshooting 🔧

### Connection Issues

**Problem**: Cannot connect to MongoDB
**Solutions**:
- Verify MongoDB is running
- Check connection string format
- Ensure network access (for Atlas)
- Check firewall settings
- Verify username/password

**Problem**: "Authentication failed"
**Solutions**:
- Double-check credentials
- Ensure user has proper permissions
- Check database access rights

### Data Loading Issues

**Problem**: No data displayed
**Solutions**:
- Verify collection has documents
- Check MongoDB query syntax
- Increase the limit
- Look for error messages in the sidebar

**Problem**: Data types incorrect
**Solutions**:
- Check source data format
- Enable "Auto-detect Types"
- Convert data types in MongoDB before loading

### Performance Issues

**Problem**: Slow loading times
**Solutions**:
- Reduce the data limit
- Use more specific MongoDB queries
- Filter data at the source
- Consider data aggregation

## Customization 🎨

### Modifying Chart Colors
Edit the color schemes in `DataVisualizer` class:
```python
color_continuous_scale="Blues"  # Change to "Reds", "Greens", etc.
```

### Adding Custom Charts
Add new visualization methods to the `DataVisualizer` class:
```python
@staticmethod
def create_custom_chart(df, params):
    # Your custom visualization logic
    pass
```

### Changing Theme
Modify the Streamlit config or CSS in the `st.markdown()` sections.

## System Requirements 📋

- **Operating System**: Windows, macOS, or Linux
- **Python**: 3.8 or higher
- **RAM**: Minimum 4GB (8GB recommended for large datasets)
- **Browser**: Modern web browser (Chrome, Firefox, Safari, Edge)
- **MongoDB**: Any version with Python driver support

## Dependencies 📦

- `streamlit`: Web application framework
- `pandas`: Data manipulation and analysis
- `plotly`: Interactive visualizations
- `pymongo`: MongoDB driver
- `numpy`: Numerical computing
- `openpyxl`: Excel file support

## Security Considerations 🔒

- Never commit connection strings with credentials to version control
- Use environment variables for sensitive information
- Implement proper authentication for production deployments
- Use SSL/TLS for MongoDB connections
- Regularly update dependencies for security patches

## Future Enhancements 🔮

Potential features for future versions:
- Advanced data transformations
- Custom color schemes
- Dashboard templates
- Scheduled data refreshes
- User authentication
- Multi-page dashboards
- Real-time data streaming
- Machine learning insights
- Report generation
- Collaborative features

## Support & Feedback 📧

For issues, questions, or suggestions:
- Check the troubleshooting section
- Review MongoDB documentation
- Test queries in MongoDB Compass first
- Verify data formats and types

## License 📄

This project is provided as-is for personal and educational use.

## Acknowledgments 🙏

Built with:
- Streamlit for the web framework
- Plotly for interactive visualizations
- MongoDB for data storage
- Pandas for data manipulation

---

**Happy Analyzing! 📊✨**

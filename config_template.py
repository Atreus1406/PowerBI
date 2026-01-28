# MongoDB Configuration Template
# Copy this file and rename to 'config.py' with your actual credentials

# MongoDB Connection Settings
MONGODB_CONFIG = {
    # Local MongoDB
    "local": {
        "connection_string": "mongodb://localhost:27017/",
        "description": "Local MongoDB instance"
    },
    
    # MongoDB Compass (usually same as local)
    "compass": {
        "connection_string": "mongodb://localhost:27017/",
        "description": "MongoDB Compass connection"
    },
    
    # MongoDB Atlas (Cloud)
    "atlas": {
        "connection_string": "mongodb+srv://<username>:<password>@cluster0.xxxxx.mongodb.net/",
        "description": "MongoDB Atlas cloud instance"
    },
    
    # MongoDB with Authentication
    "authenticated": {
        "connection_string": "mongodb://<username>:<password>@localhost:27017/",
        "description": "Local MongoDB with authentication"
    },
    
    # Custom connection
    "custom": {
        "connection_string": "YOUR_CONNECTION_STRING_HERE",
        "description": "Custom MongoDB connection"
    }
}

# Default connection to use (choose from: local, compass, atlas, authenticated, custom)
DEFAULT_CONNECTION = "local"

# Application Settings
APP_CONFIG = {
    "page_title": "Personal PowerBI Dashboard",
    "page_icon": "📊",
    "layout": "wide",
    "default_limit": 1000,
    "max_limit": 10000
}

# Visualization Settings
VIZ_CONFIG = {
    "default_theme": "plotly_white",
    "color_scale": "Blues",
    "chart_height": 400,
    "show_raw_data_default": True
}

# Export Settings
EXPORT_CONFIG = {
    "csv_encoding": "utf-8",
    "json_indent": 2,
    "excel_engine": "openpyxl"
}

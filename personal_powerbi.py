"""
Personal PowerBI Dashboard
A comprehensive business intelligence dashboard with MongoDB integration
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from pymongo import MongoClient
import numpy as np
from datetime import datetime, timedelta
import json

# Page configuration
st.set_page_config(
    page_title="Personal PowerBI Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        background-color: #f5f5f5;
    }
    .stMetric {
        background-color: white;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .css-1d391kg {
        padding: 2rem 1rem;
    }
    h1 {
        color: #1f77b4;
        font-weight: 700;
    }
    h2, h3 {
        color: #2c3e50;
    }
    .stButton>button {
        background-color: #1f77b4;
        color: white;
        border-radius: 5px;
        padding: 0.5rem 1rem;
        border: none;
        font-weight: 600;
    }
    .stButton>button:hover {
        background-color: #1558a0;
    }
    </style>
""", unsafe_allow_html=True)

class MongoDBConnector:
    """Handle MongoDB connections and queries"""
    
    def __init__(self, connection_string):
        self.connection_string = connection_string
        self.client = None
        self.db = None
        
    def connect(self, database_name=None):
        """Establish connection to MongoDB"""
        try:
            self.client = MongoClient(self.connection_string)
            # Test the connection
            self.client.admin.command('ping')
            
            if database_name:
                self.db = self.client[database_name]
            
            return True, "Connected successfully!"
        except Exception as e:
            return False, f"Connection failed: {str(e)}"
    
    def get_databases(self):
        """Get list of available databases"""
        try:
            return self.client.list_database_names()
        except Exception as e:
            st.error(f"Error fetching databases: {str(e)}")
            return []
    
    def get_collections(self, database_name):
        """Get list of collections in a database"""
        try:
            db = self.client[database_name]
            return db.list_collection_names()
        except Exception as e:
            st.error(f"Error fetching collections: {str(e)}")
            return []
    
    def fetch_data(self, database_name, collection_name, query=None, limit=1000):
        """Fetch data from a collection"""
        try:
            db = self.client[database_name]
            collection = db[collection_name]
            
            if query is None:
                query = {}
            
            cursor = collection.find(query).limit(limit)
            data = list(cursor)
            
            if data:
                # Convert to DataFrame
                df = pd.DataFrame(data)
                # Convert ObjectId to string if present
                if '_id' in df.columns:
                    df['_id'] = df['_id'].astype(str)
                return df
            else:
                return pd.DataFrame()
                
        except Exception as e:
            st.error(f"Error fetching data: {str(e)}")
            return pd.DataFrame()
    
    def get_collection_stats(self, database_name, collection_name):
        """Get statistics about a collection"""
        try:
            db = self.client[database_name]
            collection = db[collection_name]
            
            stats = {
                'count': collection.count_documents({}),
                'indexes': len(list(collection.list_indexes())),
            }
            
            return stats
        except Exception as e:
            st.error(f"Error fetching stats: {str(e)}")
            return {}

class DataVisualizer:
    """Create various visualizations for the dashboard"""
    
    @staticmethod
    def create_kpi_metrics(df, columns):
        """Create KPI metric cards"""
        cols = st.columns(len(columns))
        
        for idx, col in enumerate(columns):
            if col in df.columns:
                with cols[idx]:
                    if pd.api.types.is_numeric_dtype(df[col]):
                        value = df[col].sum()
                        avg_value = df[col].mean()
                        st.metric(
                            label=col.replace('_', ' ').title(),
                            value=f"{value:,.2f}",
                            delta=f"Avg: {avg_value:,.2f}"
                        )
                    else:
                        unique_count = df[col].nunique()
                        total_count = df[col].count()
                        st.metric(
                            label=col.replace('_', ' ').title(),
                            value=f"{unique_count:,}",
                            delta=f"Total: {total_count:,}"
                        )
    
    @staticmethod
    def create_bar_chart(df, x_col, y_col, title="Bar Chart"):
        """Create an interactive bar chart"""
        if x_col in df.columns and y_col in df.columns:
            fig = px.bar(
                df,
                x=x_col,
                y=y_col,
                title=title,
                template="plotly_white",
                color=y_col,
                color_continuous_scale="Blues"
            )
            fig.update_layout(
                height=400,
                showlegend=False,
                xaxis_title=x_col.replace('_', ' ').title(),
                yaxis_title=y_col.replace('_', ' ').title()
            )
            return fig
        return None
    
    @staticmethod
    def create_line_chart(df, x_col, y_col, title="Line Chart"):
        """Create an interactive line chart"""
        if x_col in df.columns and y_col in df.columns:
            fig = px.line(
                df,
                x=x_col,
                y=y_col,
                title=title,
                template="plotly_white",
                markers=True
            )
            fig.update_layout(
                height=400,
                xaxis_title=x_col.replace('_', ' ').title(),
                yaxis_title=y_col.replace('_', ' ').title()
            )
            return fig
        return None
    
    @staticmethod
    def create_pie_chart(df, names_col, values_col, title="Pie Chart"):
        """Create an interactive pie chart"""
        if names_col in df.columns and values_col in df.columns:
            # Aggregate data if needed
            agg_df = df.groupby(names_col)[values_col].sum().reset_index()
            
            fig = px.pie(
                agg_df,
                names=names_col,
                values=values_col,
                title=title,
                template="plotly_white",
                hole=0.4
            )
            fig.update_layout(height=400)
            return fig
        return None
    
    @staticmethod
    def create_scatter_plot(df, x_col, y_col, color_col=None, title="Scatter Plot"):
        """Create an interactive scatter plot"""
        if x_col in df.columns and y_col in df.columns:
            fig = px.scatter(
                df,
                x=x_col,
                y=y_col,
                color=color_col if color_col and color_col in df.columns else None,
                title=title,
                template="plotly_white",
                size_max=10
            )
            fig.update_layout(
                height=400,
                xaxis_title=x_col.replace('_', ' ').title(),
                yaxis_title=y_col.replace('_', ' ').title()
            )
            return fig
        return None
    
    @staticmethod
    def create_heatmap(df, x_col, y_col, value_col, title="Heatmap"):
        """Create a heatmap"""
        if all(col in df.columns for col in [x_col, y_col, value_col]):
            pivot_df = df.pivot_table(
                values=value_col,
                index=y_col,
                columns=x_col,
                aggfunc='sum'
            )
            
            fig = px.imshow(
                pivot_df,
                title=title,
                template="plotly_white",
                color_continuous_scale="Blues",
                aspect="auto"
            )
            fig.update_layout(height=400)
            return fig
        return None
    
    @staticmethod
    def create_histogram(df, col, title="Histogram"):
        """Create a histogram"""
        if col in df.columns and pd.api.types.is_numeric_dtype(df[col]):
            fig = px.histogram(
                df,
                x=col,
                title=title,
                template="plotly_white",
                nbins=30,
                color_discrete_sequence=['#1f77b4']
            )
            fig.update_layout(
                height=400,
                xaxis_title=col.replace('_', ' ').title(),
                yaxis_title="Count"
            )
            return fig
        return None
    
    @staticmethod
    def create_box_plot(df, y_col, x_col=None, title="Box Plot"):
        """Create a box plot"""
        if y_col in df.columns and pd.api.types.is_numeric_dtype(df[y_col]):
            fig = px.box(
                df,
                y=y_col,
                x=x_col if x_col and x_col in df.columns else None,
                title=title,
                template="plotly_white",
                color=x_col if x_col and x_col in df.columns else None
            )
            fig.update_layout(height=400)
            return fig
        return None

def main():
    """Main application function"""
    
    # Initialize session state
    if 'connected' not in st.session_state:
        st.session_state.connected = False
    if 'mongo_connector' not in st.session_state:
        st.session_state.mongo_connector = None
    if 'current_data' not in st.session_state:
        st.session_state.current_data = None
    
    # Header
    st.title("📊 Personal PowerBI Dashboard")
    st.markdown("---")
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # MongoDB Connection Settings
        st.subheader("MongoDB Connection")
        
        mongo_url = st.text_input(
            "MongoDB Connection String",
            value="mongodb://localhost:27017/",
            type="password",
            help="Enter your MongoDB connection string (e.g., mongodb://localhost:27017/ or MongoDB Atlas connection string)"
        )
        
        if st.button("Connect to MongoDB", use_container_width=True):
            with st.spinner("Connecting..."):
                connector = MongoDBConnector(mongo_url)
                success, message = connector.connect()
                
                if success:
                    st.session_state.connected = True
                    st.session_state.mongo_connector = connector
                    st.success(message)
                else:
                    st.session_state.connected = False
                    st.error(message)
        
        # Database and Collection Selection
        if st.session_state.connected:
            st.markdown("---")
            st.subheader("Data Source")
            
            databases = st.session_state.mongo_connector.get_databases()
            selected_db = st.selectbox(
                "Select Database",
                options=databases,
                help="Choose the database to work with"
            )
            
            if selected_db:
                collections = st.session_state.mongo_connector.get_collections(selected_db)
                selected_collection = st.selectbox(
                    "Select Collection",
                    options=collections,
                    help="Choose the collection to visualize"
                )
                
                # Data fetch options
                st.markdown("---")
                st.subheader("Query Options")
                
                query_text = st.text_area(
                    "MongoDB Query (JSON)",
                    value="{}",
                    height=100,
                    help="Enter a MongoDB query in JSON format. Leave as {} to fetch all documents."
                )
                
                limit = st.slider(
                    "Limit Results",
                    min_value=10,
                    max_value=10000,
                    value=1000,
                    step=10,
                    help="Maximum number of documents to fetch"
                )
                
                if st.button("Fetch Data", use_container_width=True):
                    with st.spinner("Fetching data..."):
                        try:
                            query = json.loads(query_text)
                            df = st.session_state.mongo_connector.fetch_data(
                                selected_db,
                                selected_collection,
                                query,
                                limit
                            )
                            
                            if not df.empty:
                                st.session_state.current_data = df
                                st.success(f"Loaded {len(df)} records!")
                                
                                # Show collection stats
                                stats = st.session_state.mongo_connector.get_collection_stats(
                                    selected_db,
                                    selected_collection
                                )
                                st.info(f"Total documents: {stats.get('count', 'N/A')}")
                            else:
                                st.warning("No data found with the current query.")
                        except json.JSONDecodeError:
                            st.error("Invalid JSON query. Please check your syntax.")
                        except Exception as e:
                            st.error(f"Error: {str(e)}")
        
        # Additional options
        st.markdown("---")
        st.subheader("Display Options")
        show_raw_data = st.checkbox("Show Raw Data Table", value=True)
        auto_detect_types = st.checkbox("Auto-detect Chart Types", value=True)
    
    # Main content area
    if st.session_state.current_data is not None and not st.session_state.current_data.empty:
        df = st.session_state.current_data
        
        # Overview section
        st.header("📈 Data Overview")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Records", f"{len(df):,}")
        with col2:
            st.metric("Columns", len(df.columns))
        with col3:
            numeric_cols = df.select_dtypes(include=[np.number]).columns
            st.metric("Numeric Columns", len(numeric_cols))
        with col4:
            missing = df.isnull().sum().sum()
            st.metric("Missing Values", f"{missing:,}")
        
        st.markdown("---")
        
        # Data quality insights
        with st.expander("🔍 Data Quality Insights", expanded=False):
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Data Types")
                dtype_df = pd.DataFrame({
                    'Column': df.dtypes.index,
                    'Type': df.dtypes.values.astype(str)
                })
                st.dataframe(dtype_df, use_container_width=True, hide_index=True)
            
            with col2:
                st.subheader("Missing Values")
                missing_df = pd.DataFrame({
                    'Column': df.columns,
                    'Missing': df.isnull().sum().values,
                    'Percentage': (df.isnull().sum().values / len(df) * 100).round(2)
                })
                missing_df = missing_df[missing_df['Missing'] > 0]
                if not missing_df.empty:
                    st.dataframe(missing_df, use_container_width=True, hide_index=True)
                else:
                    st.success("No missing values found!")
        
        # Visualization section
        st.header("📊 Visualizations")
        
        # Get numeric and categorical columns
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        categorical_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
        all_cols = df.columns.tolist()
        
        # Create tabs for different visualization types
        tab1, tab2, tab3, tab4 = st.tabs([
            "📊 Charts",
            "📈 Trends",
            "🎯 Correlations",
            "📋 Custom"
        ])
        
        with tab1:
            st.subheader("Standard Charts")
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Bar Chart
                if numeric_cols and categorical_cols:
                    st.markdown("##### Bar Chart")
                    bar_x = st.selectbox("X-axis (Category)", categorical_cols, key="bar_x")
                    bar_y = st.selectbox("Y-axis (Value)", numeric_cols, key="bar_y")
                    
                    if bar_x and bar_y:
                        agg_df = df.groupby(bar_x)[bar_y].sum().reset_index().sort_values(
                            bar_y, ascending=False
                        ).head(20)
                        fig = DataVisualizer.create_bar_chart(
                            agg_df, bar_x, bar_y, f"{bar_y} by {bar_x}"
                        )
                        if fig:
                            st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                # Pie Chart
                if numeric_cols and categorical_cols:
                    st.markdown("##### Pie Chart")
                    pie_names = st.selectbox("Categories", categorical_cols, key="pie_names")
                    pie_values = st.selectbox("Values", numeric_cols, key="pie_values")
                    
                    if pie_names and pie_values:
                        agg_df = df.groupby(pie_names)[pie_values].sum().reset_index().sort_values(
                            pie_values, ascending=False
                        ).head(10)
                        fig = DataVisualizer.create_pie_chart(
                            agg_df, pie_names, pie_values, f"{pie_values} Distribution"
                        )
                        if fig:
                            st.plotly_chart(fig, use_container_width=True)
            
            col3, col4 = st.columns(2)
            
            with col3:
                # Histogram
                if numeric_cols:
                    st.markdown("##### Histogram")
                    hist_col = st.selectbox("Select Column", numeric_cols, key="hist_col")
                    
                    if hist_col:
                        fig = DataVisualizer.create_histogram(
                            df, hist_col, f"Distribution of {hist_col}"
                        )
                        if fig:
                            st.plotly_chart(fig, use_container_width=True)
            
            with col4:
                # Box Plot
                if numeric_cols:
                    st.markdown("##### Box Plot")
                    box_y = st.selectbox("Y-axis (Numeric)", numeric_cols, key="box_y")
                    box_x = st.selectbox(
                        "X-axis (Category, Optional)",
                        ["None"] + categorical_cols,
                        key="box_x"
                    )
                    
                    if box_y:
                        box_x_val = None if box_x == "None" else box_x
                        fig = DataVisualizer.create_box_plot(
                            df, box_y, box_x_val, f"Box Plot of {box_y}"
                        )
                        if fig:
                            st.plotly_chart(fig, use_container_width=True)
        
        with tab2:
            st.subheader("Trend Analysis")
            
            # Try to detect date columns
            date_cols = []
            for col in df.columns:
                try:
                    pd.to_datetime(df[col])
                    date_cols.append(col)
                except:
                    pass
            
            if date_cols and numeric_cols:
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("##### Line Chart")
                    line_x = st.selectbox("X-axis (Date/Time)", date_cols, key="line_x")
                    line_y = st.selectbox("Y-axis (Value)", numeric_cols, key="line_y")
                    
                    if line_x and line_y:
                        temp_df = df.copy()
                        temp_df[line_x] = pd.to_datetime(temp_df[line_x])
                        temp_df = temp_df.sort_values(line_x)
                        
                        fig = DataVisualizer.create_line_chart(
                            temp_df, line_x, line_y, f"{line_y} Over Time"
                        )
                        if fig:
                            st.plotly_chart(fig, use_container_width=True)
                
                with col2:
                    st.markdown("##### Time Series Aggregation")
                    agg_period = st.selectbox(
                        "Aggregation Period",
                        ["Daily", "Weekly", "Monthly"],
                        key="agg_period"
                    )
                    
                    if line_x and line_y:
                        temp_df = df.copy()
                        temp_df[line_x] = pd.to_datetime(temp_df[line_x])
                        
                        if agg_period == "Daily":
                            temp_df['period'] = temp_df[line_x].dt.date
                        elif agg_period == "Weekly":
                            temp_df['period'] = temp_df[line_x].dt.to_period('W').astype(str)
                        else:
                            temp_df['period'] = temp_df[line_x].dt.to_period('M').astype(str)
                        
                        agg_df = temp_df.groupby('period')[line_y].sum().reset_index()
                        
                        fig = px.area(
                            agg_df,
                            x='period',
                            y=line_y,
                            title=f"{agg_period} {line_y}",
                            template="plotly_white"
                        )
                        fig.update_layout(height=400)
                        st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No date columns detected. Add date/time columns for trend analysis.")
        
        with tab3:
            st.subheader("Correlation Analysis")
            
            if len(numeric_cols) >= 2:
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("##### Scatter Plot")
                    scatter_x = st.selectbox("X-axis", numeric_cols, key="scatter_x")
                    scatter_y = st.selectbox("Y-axis", numeric_cols, key="scatter_y", index=min(1, len(numeric_cols)-1))
                    scatter_color = st.selectbox(
                        "Color By (Optional)",
                        ["None"] + categorical_cols,
                        key="scatter_color"
                    )
                    
                    if scatter_x and scatter_y:
                        color_val = None if scatter_color == "None" else scatter_color
                        fig = DataVisualizer.create_scatter_plot(
                            df, scatter_x, scatter_y, color_val,
                            f"{scatter_y} vs {scatter_x}"
                        )
                        if fig:
                            st.plotly_chart(fig, use_container_width=True)
                
                with col2:
                    st.markdown("##### Correlation Matrix")
                    
                    corr_cols = st.multiselect(
                        "Select Columns",
                        numeric_cols,
                        default=numeric_cols[:min(5, len(numeric_cols))],
                        key="corr_cols"
                    )
                    
                    if len(corr_cols) >= 2:
                        corr_matrix = df[corr_cols].corr()
                        
                        fig = px.imshow(
                            corr_matrix,
                            title="Correlation Heatmap",
                            template="plotly_white",
                            color_continuous_scale="RdBu",
                            aspect="auto",
                            text_auto=".2f"
                        )
                        fig.update_layout(height=400)
                        st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("Need at least 2 numeric columns for correlation analysis.")
        
        with tab4:
            st.subheader("Custom Visualization")
            
            st.markdown("Create your own custom visualization:")
            
            chart_type = st.selectbox(
                "Chart Type",
                ["Bar", "Line", "Scatter", "Pie", "Histogram", "Box"],
                key="custom_chart_type"
            )
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                if chart_type in ["Bar", "Line", "Scatter"]:
                    custom_x = st.selectbox("X-axis", all_cols, key="custom_x")
                elif chart_type == "Pie":
                    custom_x = st.selectbox("Names", categorical_cols, key="custom_x")
                else:
                    custom_x = st.selectbox("Column", all_cols, key="custom_x")
            
            with col2:
                if chart_type in ["Bar", "Line", "Scatter", "Pie"]:
                    custom_y = st.selectbox(
                        "Y-axis" if chart_type != "Pie" else "Values",
                        numeric_cols,
                        key="custom_y"
                    )
                else:
                    custom_y = None
            
            with col3:
                custom_title = st.text_input("Chart Title", "Custom Chart", key="custom_title")
            
            if st.button("Generate Chart", use_container_width=True):
                fig = None
                
                if chart_type == "Bar" and custom_x and custom_y:
                    agg_df = df.groupby(custom_x)[custom_y].sum().reset_index()
                    fig = DataVisualizer.create_bar_chart(agg_df, custom_x, custom_y, custom_title)
                elif chart_type == "Line" and custom_x and custom_y:
                    fig = DataVisualizer.create_line_chart(df, custom_x, custom_y, custom_title)
                elif chart_type == "Scatter" and custom_x and custom_y:
                    fig = DataVisualizer.create_scatter_plot(df, custom_x, custom_y, None, custom_title)
                elif chart_type == "Pie" and custom_x and custom_y:
                    agg_df = df.groupby(custom_x)[custom_y].sum().reset_index()
                    fig = DataVisualizer.create_pie_chart(agg_df, custom_x, custom_y, custom_title)
                elif chart_type == "Histogram" and custom_x:
                    fig = DataVisualizer.create_histogram(df, custom_x, custom_title)
                elif chart_type == "Box" and custom_x:
                    fig = DataVisualizer.create_box_plot(df, custom_x, None, custom_title)
                
                if fig:
                    st.plotly_chart(fig, use_container_width=True)
        
        # Raw data table
        if show_raw_data:
            st.markdown("---")
            st.header("📋 Raw Data")
            
            col1, col2 = st.columns([3, 1])
            with col1:
                search_term = st.text_input("🔍 Search in table", "")
            with col2:
                rows_to_show = st.selectbox("Rows to display", [10, 25, 50, 100, 500], index=1)
            
            display_df = df.copy()
            
            if search_term:
                mask = display_df.astype(str).apply(
                    lambda x: x.str.contains(search_term, case=False, na=False)
                ).any(axis=1)
                display_df = display_df[mask]
            
            st.dataframe(
                display_df.head(rows_to_show),
                use_container_width=True,
                height=400
            )
            
            # Download options
            col1, col2, col3 = st.columns(3)
            with col1:
                csv = df.to_csv(index=False).encode('utf-8')
                st.download_button(
                    label="Download as CSV",
                    data=csv,
                    file_name="data_export.csv",
                    mime="text/csv",
                    use_container_width=True
                )
            
            with col2:
                json_str = df.to_json(orient='records', indent=2)
                st.download_button(
                    label="Download as JSON",
                    data=json_str,
                    file_name="data_export.json",
                    mime="application/json",
                    use_container_width=True
                )
            
            with col3:
                excel_buffer = pd.ExcelWriter('temp.xlsx', engine='openpyxl')
                df.to_excel(excel_buffer, index=False)
                excel_buffer.close()
                
                with open('temp.xlsx', 'rb') as f:
                    excel_data = f.read()
                
                st.download_button(
                    label="Download as Excel",
                    data=excel_data,
                    file_name="data_export.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    use_container_width=True
                )
    
    else:
        # Welcome screen
        st.info("👈 Connect to MongoDB and select a collection to get started!")
        
        st.markdown("""
        ### 🚀 Getting Started
        
        1. **Connect to MongoDB**: Enter your MongoDB connection string in the sidebar
        2. **Select Database**: Choose the database you want to work with
        3. **Select Collection**: Pick a collection to visualize
        4. **Fetch Data**: Click the "Fetch Data" button to load your data
        5. **Explore**: Use the various visualization tabs to analyze your data
        
        ### 📊 Features
        
        - **Multiple Chart Types**: Bar, Line, Pie, Scatter, Histogram, Box plots
        - **Trend Analysis**: Time series analysis and aggregations
        - **Correlation Analysis**: Scatter plots and correlation matrices
        - **Custom Visualizations**: Build your own charts
        - **Data Export**: Download data in CSV, JSON, or Excel format
        - **Interactive Filtering**: Search and filter your data
        - **Real-time Updates**: Refresh data with new queries
        
        ### 💡 Tips
        
        - Use MongoDB queries to filter data before visualization
        - Adjust the limit slider for better performance with large datasets
        - Enable "Auto-detect Chart Types" for intelligent suggestions
        - Use the custom visualization tab for specific chart requirements
        """)

if __name__ == "__main__":
    main()

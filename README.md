# 🍜 Chicken Noodles Analytics Dashboard

A comprehensive Streamlit application for visualizing and analyzing chicken noodles (Mie Ayam) data with multiple interactive visualizations.

## Features

- 📊 **5 Different Visualization Types:**
  - Pie Chart: Sales distribution by region
  - Bar Chart: Regional sales performance comparison
  - Line Chart: Monthly sales trends over time
  - Area Chart: Ingredient usage vs cost analysis
  - Map Visualization: Geographic sales distribution

- 🖼️ **Image Display:** Shows the delicious mieayam.jpg image
- 📈 **Interactive Dashboard:** Dropdown menu to switch between visualizations
- 📱 **Responsive Design:** Clean, modern UI with professional styling
- 💡 **Detailed Explanations:** Each visualization includes analysis and insights

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the Streamlit application:
```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

## Dashboard Components

1. **Header Section:** Title, image, and description
2. **Sidebar:** Navigation dropdown and quick statistics
3. **Main Content:** Interactive visualizations based on selection
4. **Metrics:** Key performance indicators for each visualization

## Data Overview

The dashboard includes sample data for:
- Regional sales performance (7 major cities in Indonesia)
- Ingredient distribution and cost analysis
- 12-month time series sales data
- Geographic distribution map
- Popular toppings and preferences

## Technologies Used

- **Streamlit:** Web application framework
- **Plotly:** Interactive visualizations
- **Pandas:** Data manipulation
- **NumPy:** Numerical computations
- **Pillow:** Image processing

## Notes

- Ensure `mieayam.jpg` is in the same directory as `app.py`
- All data is generated programmatically for demonstration purposes
- The application uses caching for optimal performance


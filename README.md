# 🌍 Afrobarometer Data Explorer

A professional, modular data exploration platform for Afrobarometer Round 9 survey data with **complete human-readable labeling**. Features both a Jupyter notebook for detailed analysis and a comprehensive Streamlit web application with labeled data throughout.

## ✨ **Key Features**

- **🎯 Complete Data Labeling**: All 421 variables and 53,444 observations display with human-readable labels
- **📚 Official Codebook Integration**: Uses official Afrobarometer Round 9 code list
- **🔍 Interactive Data Explorer**: Filter, visualize, and analyze with labeled data
- **📊 Professional Visualizations**: Charts show meaningful labels instead of codes
- **💾 Smart Export**: Download data with readable headers and values

## 🏗️ Project Structure

```
Afrobarometer/
├── app/                          # Main application package
│   ├── components/              # UI components
│   │   └── sidebar.py          # Sidebar with filters and controls
│   ├── pages/                  # Page components
│   │   ├── overview.py         # Dataset overview page
│   │   ├── visualizations.py   # Data visualizations page
│   │   └── data_preview.py     # Interactive data preview page
│   ├── utils/                  # Utility modules
│   │   ├── data_loader.py      # Data loading with labeling
│   │   ├── visualizations.py   # Chart creation functions
│   │   ├── export.py           # Data export functionality
│   │   ├── codebook_handler.py # Codebook management
│   │   ├── official_codebook_loader.py # Official codebook integration
│   │   └── pdf_codebook_extractor.py # PDF codebook extraction
│   └── __init__.py
├── config/                     # Configuration
│   ├── settings.py            # Application settings
│   └── __init__.py
├── data/                      # Data files
│   ├── raw_data/             # Original SPSS files
│   └── reference/            # Codebooks and documentation
│       ├── AB_R9.MergeCodebook_25Jun24.final_.pdf # Official PDF codebook
│       └── afrobarometer_round9_codelist.xlsx     # Official Excel code list
├── tests/                    # Test files
├── docs/                     # Documentation
├── afrobarometer_env/        # Virtual environment
├── app.py                    # Main Streamlit application
├── afrobarometer_data_analysis.ipynb  # Jupyter notebook
├── extract_pdf_codebook.py  # PDF codebook extraction utility
├── requirements.txt          # Python dependencies
├── run_app.sh               # Application launcher
└── README.md                # This file
```

## 🚀 Quick Start

### 1. Clone the Repository

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/Afrobarometer-Data-Explorer.git
cd Afrobarometer-Data-Explorer
```

### 2. Download the Data

The Afrobarometer data file is large (~100MB) and not included in the repository. Download it automatically:

```bash
# Download the official data file
python download_data.py
```

**Alternative:** Download manually from the [official Afrobarometer website](https://www.afrobarometer.org/wp-content/uploads/2025/06/R9.Merge_39ctry.20Nov23.final_.release_Updated.4Jun25-3.sav) and place it in `data/raw_data/`

### 3. Setup Environment

```bash
# Run the launcher script (handles everything automatically)
./run_app.sh
```

### 2. Manual Setup (Alternative)

```bash
# Create and activate virtual environment
python -m venv afrobarometer_env
source afrobarometer_env/bin/activate  # On Windows: afrobarometer_env\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
streamlit run app.py
```

### 3. Access the Application

The app will open in your browser at: **http://localhost:8501**

## 📊 Features

### 🏷️ **Complete Data Labeling System**

**Before (Raw Data):**
- Column headers: `Q1`, `Q2`, `COUNTRY`, `URBRUR`
- Data values: `1`, `2`, `3`, `4`, `5`, `8`, `9`
- Country codes: `2`, `3`, `4`, `16`, `28`, `33`

**After (Labeled Data):**
- Column headers: `Q1. Age (Q1)`, `Q2. Language spoken in home (Q2)`, `Country (COUNTRY)`, `Urban or Rural Primary Sampling Unit (URBRUR)`
- Data values: `Very bad`, `Fairly bad`, `Neither good nor bad`, `Fairly good`, `Very good`, `Refused`, `Don't know`
- Country names: `Angola`, `Benin`, `Botswana`, `Kenya`, `Nigeria`, `South Africa`

### 🌐 Streamlit Web Application

#### **Interactive Dashboard**
- **7 Comprehensive Tabs**: Overview, Visualizations, Data Preview, Summary Stats, Export, Codebook, PDF Extraction
- **Real-time Filtering**: Filter by country and variable type with labeled options
- **Responsive Design**: Works on desktop and mobile devices
- **Professional UI**: Clean, intuitive interface with custom styling
- **Labeled Everything**: All data displays with human-readable labels

#### **Data Exploration**
- **Country Selection**: Filter data by any of the 39 countries
- **Variable Analysis**: Interactive charts for numeric and categorical variables
- **Data Comparison**: Cross-variable analysis and correlation
- **Missing Data Visualization**: Heatmaps and comprehensive analysis

#### **Visualizations**
- **Distribution Plots**: Histograms and bar charts
- **Box Plots**: Statistical summaries for numeric variables
- **Scatter Plots**: Correlation analysis between variables
- **Pie Charts**: Categorical variable distributions
- **Interactive Charts**: Powered by Plotly for zooming and filtering

#### **Data Export**
- **Multiple Formats**: CSV, Excel, JSON
- **Filtered Data**: Export only selected country/variables
- **Metadata Export**: Include variable labels in Excel files
- **Summary Reports**: Generate comprehensive markdown reports

### 📓 Jupyter Notebook

#### **Comprehensive Analysis**
- **Data Loading**: Reads SPSS files with full metadata preservation
- **Dataset Exploration**: Overview, column information, data types
- **Metadata Analysis**: Variable labels and value labels from SPSS format
- **Missing Values Analysis**: Detailed missing data assessment
- **Country Distribution**: Automatic detection and analysis
- **Data Visualization**: Missing values plots, distribution histograms
- **Data Export**: Save in CSV and Parquet formats

## 🔧 Technical Architecture

### **Modular Design**
- **Separation of Concerns**: Each module has a specific responsibility
- **Reusable Components**: UI components can be easily modified
- **Clean Code**: Well-documented, maintainable codebase
- **Error Handling**: Robust error handling throughout

### **Key Modules**

#### **Data Loading (`app/utils/data_loader.py`)**
- Loads SPSS files with `pyreadstat`
- Preserves variable labels and value labels
- Provides data filtering and processing functions
- Caches data for performance

#### **Visualizations (`app/utils/visualizations.py`)**
- Creates interactive charts using Plotly
- Handles both numeric and categorical variables
- Provides consistent styling and formatting
- Supports various chart types

#### **Export (`app/utils/export.py`)**
- Exports data in multiple formats
- Generates summary reports
- Handles metadata inclusion
- Provides filename generation

#### **Configuration (`config/settings.py`)**
- Centralized application settings
- File paths and constants
- Visualization settings
- Export configurations

### **Performance Optimizations**
- **Data Caching**: Streamlit caches loaded data
- **Lazy Loading**: Variables loaded on demand
- **Efficient Filtering**: Pandas-based filtering
- **Memory Management**: Optimized for large datasets

## 📈 Usage Examples

### **Streamlit App**

1. **Select Country**: Use sidebar to filter by specific country
2. **Choose Variables**: Select variable type and specific variables
3. **Explore Data**: Use tabs to view overview, visualizations, and statistics
4. **Export Results**: Download filtered data or summary reports

### **Jupyter Notebook**

1. **Load Data**: Run cells to load and explore the dataset
2. **Analyze Variables**: Use provided code to analyze specific variables
3. **Create Visualizations**: Customize plots for your analysis
4. **Export Data**: Save processed data for further analysis

## 🛠️ Development

### **Adding New Features**

1. **New Visualizations**: Add functions to `app/utils/visualizations.py`
2. **New Pages**: Create components in `app/pages/`
3. **New Utilities**: Add functions to `app/utils/`
4. **Configuration**: Update `config/settings.py`

### **Testing**

```bash
# Run tests (when implemented)
pytest tests/

# Check code quality
flake8 app/
```

### **Code Style**

- Follow PEP 8 guidelines
- Use type hints where appropriate
- Document functions with docstrings
- Keep functions focused and small

## 📚 Dependencies

### **Core Libraries**
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical operations
- **pyreadstat**: SPSS file reading
- **streamlit**: Web application framework

### **Visualization**
- **plotly**: Interactive visualizations
- **matplotlib**: Static plotting
- **seaborn**: Statistical visualizations

### **Export**
- **openpyxl**: Excel file support
- **pyarrow**: Parquet file support

### **Analysis**
- **scipy**: Statistical analysis

## 📄 Data Source

- **Dataset**: Afrobarometer Round 9 (39 countries)
- **File**: R9.Merge_39ctry.20Nov23.final_.release_Updated.4Jun25-3.sav
- **Codebook**: AB_R9.MergeCodebook_25Jun24.final_.pdf
- **Official Data URL**: [Download from Afrobarometer](https://www.afrobarometer.org/wp-content/uploads/2025/06/R9.Merge_39ctry.20Nov23.final_.release_Updated.4Jun25-3.sav)
- **Source**: [Afrobarometer](https://www.afrobarometer.org/)

### 📥 **Data Download**

The data file is **not included** in this repository due to its large size (~100MB). Users must download it separately:

1. **Automatic Download**: Run `python download_data.py`
2. **Manual Download**: Visit the [official URL](https://www.afrobarometer.org/wp-content/uploads/2025/06/R9.Merge_39ctry.20Nov23.final_.release_Updated.4Jun25-3.sav) and save to `data/raw_data/`

The application will guide you through the download process if the data file is missing.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes
4. Test thoroughly
5. Commit your changes: `git commit -m "Add feature"`
6. Push to the branch: `git push origin feature-name`
7. Submit a pull request

## 📄 License

This project is for educational and research purposes. Please refer to Afrobarometer's data usage policies for the survey data.

## 🆘 Support

### **Common Issues**

1. **Data file not found**: Ensure the .sav file is in `data/raw_data/`
2. **Import errors**: Make sure virtual environment is activated
3. **Port conflicts**: Change port in `run_app.sh` if 8501 is busy

### **Getting Help**

1. Check the Jupyter notebook for detailed analysis examples
2. Review the Streamlit app documentation
3. Consult the Afrobarometer codebook for variable definitions
4. Check the requirements.txt for dependency issues

## 🎯 Roadmap

### **Planned Features**
- [ ] Advanced statistical analysis tools
- [ ] Machine learning integration
- [ ] Custom dashboard creation
- [ ] Data quality assessment tools
- [ ] Automated report generation
- [ ] Multi-language support

### **Performance Improvements**
- [ ] Database integration for large datasets
- [ ] Advanced caching strategies
- [ ] Parallel processing for computations
- [ ] Memory optimization

---

**Built with ❤️ for data exploration and analysis**

*This project demonstrates professional software development practices with clean architecture, modular design, and comprehensive documentation.*
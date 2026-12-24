# Used_Car_Price_Analysis
A Python-based data analysis project that explores automobile pricing trends using the UCI Automobile Dataset. Includes data preprocessing, exploratory data analysis, statistical testing, and visualizations to understand the factors affecting used car prices.
# 🚗 Used Car Price Analysis

## 📌 Project Overview

This project focuses on analyzing automobile data to understand the factors that affect used car prices. Using Python libraries, I performed data cleaning, data preprocessing, exploratory data analysis (EDA), statistical analysis, and data visualization to identify relationships between car features and their prices.

The project uses the **Automobile Dataset from the UCI Machine Learning Repository**.

## 🎯 Objectives

- Analyze automobile data to understand pricing trends.
- Identify factors that influence car prices.
- Perform data cleaning and preprocessing.
- Normalize numerical features.
- Categorize car prices using binning.
- Visualize relationships between car features and prices.
- Perform statistical analysis using ANOVA.
- Understand the relationship between engine size and car price.

## 📂 Dataset Information

- **Dataset:** Automobile Dataset
- **Source:** UCI Machine Learning Repository
- **Total Records:** 205
- **Total Attributes:** 26
- **Target Variable:** Price

Dataset Link: https://archive.ics.uci.edu/dataset/10/automobile

## 🛠️ Technologies & Libraries Used

- Python
- Google Colab
- Pandas – Data manipulation and analysis
- NumPy – Numerical computations
- Matplotlib – Data visualization
- Seaborn – Statistical visualization
- SciPy – Statistical analysis

## 🔍 Project Workflow

### 1. Data Collection
Loaded the automobile dataset from the UCI Machine Learning Repository.

### 2. Data Cleaning
- Handled missing values.
- Checked data types.
- Converted numerical columns into appropriate formats.

### 3. Data Preprocessing
- Normalized length, width, and height.
- Converted city MPG into L/100km.
- Categorized car prices into Low, Medium, and High groups using binning.

### 4. Exploratory Data Analysis (EDA)
Performed different visualizations:

- Boxplot of car prices.
- Drive wheels vs. car prices.
- Engine size vs. car prices.
- Regression plot of engine size and price.
- Heatmap of average prices by drive wheels and body style.

### 5. Statistical Analysis
Performed ANOVA to compare the average prices of Honda and Subaru vehicles.

## 📊 Key Analysis

| Analysis | Purpose |
|---|---|
| Price Boxplot | Understand price distribution and outliers |
| Drive Wheels vs Price | Compare prices across drive-wheel types |
| Engine Size vs Price | Analyze the relationship between engine size and price |
| Price Binning | Categorize cars into price groups |
| Pivot Table & Heatmap | Compare average prices by body style and drive wheels |
| ANOVA | Compare Honda and Subaru average prices |
| Regression Plot | Observe the trend between engine size and price |

## 📈 Results & Insights

The analysis helps explore:

- How engine size is related to automobile prices.
- How drive-wheel configuration affects average prices.
- How different body styles compare in terms of price.
- How Honda and Subaru prices compare statistically.
- How automobile prices are distributed across different categories.

*Note: Specific numerical findings should be added after evaluating the actual analysis results.*

## 🚀 How to Run This Project

1. Clone this repository:

   ```bash
   git clone https://github.com/Hardev683/Used_Car_Price_Analysis.git
   ```

2. Open the project folder.

3. Install the required libraries:

   ```bash
   pip install pandas numpy matplotlib seaborn scipy
   ```

4. Open the Jupyter Notebook in Google Colab or Jupyter Notebook.

5. Run all cells to reproduce the analysis.

## 📁 Project Structure

```text
Used-Car-Price-Analysis/
│
├── Used_Car_Price_Analysis.ipynb
├── README.md
└── images/
    └── analysis_visualizations.png
```

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

- Data manipulation using Pandas.
- Numerical operations using NumPy.
- Data visualization using Matplotlib and Seaborn.
- Exploratory Data Analysis (EDA).
- Data normalization and binning.
- Statistical hypothesis testing using ANOVA.
- Analyzing real-world automobile datasets.

## 👨‍💻 Author

**Hardev Jagani**

GitHub: https://github.com/Hardev683

LinkedIn: https://www.linkedin.com/in/hardev-jagani/

---

⭐ If you find this project useful, consider giving this repository a star!


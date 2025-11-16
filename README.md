# UK Retail Footfall × Card Spending Analysis & Predictive Modelling  
*A Data Science Portfolio Project*  

This project analyses the relationship between **UK high-street footfall** and **weekly card spending patterns**, using publicly available ONS (Office for National Statistics) datasets.

The goal is twofold:

1. **EDA (Exploratory Data Analysis):**  
   Understand region-level differences in retail activity across the UK, compare site types (Town & City Centres, Retail Parks, District/Local Centres), and analyse how each region deviates from national high-street trends.

2. **Predictive Modelling:**  
   Build a clean modelling pipeline that predicts **weekly UK card spending trends** using **national-level high-street footfall activity**.

This project demonstrates end-to-end data science skills in:
- Data collection  
- Cleaning & preprocessing  
- Tidy data transformation  
- Feature creation (national footfall index)  
- Exploratory analysis (region × site-type patterns)  
- Time-series preparation  
- Professional repository structure (`src/`, `data/processed/`, modular scripts)

---

## 🗂️ Project Structure

```

data/
    - raw/ (optional)
    - processed/
    - footfall_tidy_with_uk.csv
    - footfall_town_city_with_uk.csv
    - credit_clean.csv

notebooks/
    - 01_data_loading.ipynb
    - 02_data_preprocessing.ipynb

src/
    - data_loader.py
    - data_saver.py
    - data_preprocessor.py

README.md
```

---

## 📊 Data Sources

### **Retail Footfall (ONS)**  
https://www.ons.gov.uk/economy/economicoutputandproductivity/output/datasets/ukretailfootfall

Contains weekly footfall indices for:  
- **12 UK regions**  
- **3 site types:**  
  - Town and City Centres  
  - Retail Parks  
  - District or Local Centres

These coverage types allow rich EDA across regions and site categories.

---

### **Credit & Debit Card Payments (ONS)**  
https://www.ons.gov.uk/economy/economicoutputandproductivity/output/datasets/ukcreditanddebitcardpayments/current

Provides a **national weekly index** of consumer card spending.  
This series is used as the modelling target.

---

## 🔧 Processing Steps (Summary)

### 1️⃣ Data Loading  
All raw datasets are loaded through a dedicated module:

```python
from data_loader import load_footfall_raw, load_credit_spending_raw
```

This module:
- Automatically detects the latest ONS Excel file  
- Automatically finds the correct sheet using keyword matching  
- Applies correct header offsets  
- Parses dates reliably  

---

### 2️⃣ Footfall Preprocessing (B-Strategy)  
We transform footfall data from wide → tidy format:

```
Date | region | site_type | footfall_index
```

Then we compute the **national Town & City Centres average** for each date:

```
Date | footfall_uk_town_city_index
```

Finally, we **merge** this national high-street index back into the tidy dataset:

```
Date | region | site_type | footfall_index | footfall_uk_town_city_index
```

This structure enables:
- Rich EDA (region-level, site-type-level, deviation analysis)
- Clean modelling (UK-level index is already computed)

---

### 3️⃣ Credit Spending Preprocessing  
The card spending dataset is simplified:

```
date | card_spend_index
```

Then aligned to match the available date range in footfall.

---

### 4️⃣ Saving Processed Data  
A custom utility saves all processed datasets:

```python
from data_saver import save_processed_df
save_processed_df(df, name="footfall_tidy_with_uk", data_dir=DATA_DIR)
```

Ensures:
- Consistent file structure  
- Single source of truth for all processed data  

---

## 📈 Next Steps (Roadmap)

### ✔️ Completed  
- Raw data loading module  
- Tidy transformation  
- National footfall index creation  
- Footfall + credit preprocessing  
- Processed data saving utilities  

### 🔜 Upcoming  
- EDA notebook with region × site-type visualisations  
- Time-series merging and feature engineering  
- Predictive modelling (linear models + tree-based + baseline naive models)  
- Model evaluation & insights  
- Final report

---

## 🎯 Why This Project Matters (Job-Market Focus)

This project simulates a **real UK retail analytics task**:

- High-street health monitoring  
- Regional performance comparison  
- Consumer spending trend analysis  
- Combining multiple ONS economic indicators  
- Clear separation between **EDA datasets** and **modelling datasets**  
- Professional code structure and reproducible pipelines  

It demonstrates skills that UK employers look for in junior data scientists:
- Clean data engineering  
- Tidy data principles  
- Clear feature creation  
- Analytical storytelling  
- Versioned data workflow (`raw` → `processed`)  
- Reusable modules (`src/*.py`)

---

## 📬 Contact

If you want to discuss improvements or have questions about the data sources, feel free to reach out via [![Email](https://img.shields.io/badge/Email-ykerimciger@gmail.com-blue?style=flat&logo=gmail) ](mailto:ykerimciger@gmail.com)
---

# 🚀 End-to-End UK Retail Behaviour Analysis  
This repository represents a full, professional-level data science workflow — from raw ONS datasets to modelling-ready features — built with clarity, reproducibility, and real-world application in mind.

# 🍴 Food Social Media Analytics Dashboard

A **3-page interactive Streamlit dashboard** for analyzing food-brand social media performance, engagement, content performance, audience behavior, sentiment, and virality.

The dashboard uses **Python, Streamlit, Pandas, and Plotly** to transform social media data into interactive charts, KPIs, filters, and performance insights.

---

## 📌 Project Overview

The **Food Social Media Analytics Dashboard** helps analyze how food brands perform on social media.

It provides insights into:

* Social media engagement
* Brand performance
* Food category performance
* Content performance
* Audience demographics
* Sentiment
* Reactions
* Virality
* Campaign performance
* Device usage
* Weekend vs weekday performance

The dashboard contains **three pages**:

1. **Overview**
2. **Content Performance**
3. **Audience & Sentiment**

---

# 📊 Dashboard Pages

## 1. Overview

The Overview page provides a high-level summary of social media activity.

### Key Performance Indicators

* **Total Posts**
* **Total Engagement**
* **Average Engagement Rate**
* **Average Sentiment Score**
* **Average Virality Score**

### Visualizations

* 📈 Engagement Trend
* 🏆 Brand Performance
* 🍔 Food Category Performance
* 🍩 Engagement Category Distribution
* 📢 Campaign Performance

### Filters

Users can filter the dashboard by:

* Brand
* Region
* Quarter
* Campaign Type

---

## 2. Content Performance

This page analyzes how different types of content perform.

### Key Performance Indicators

* Total Likes
* Total Shares
* Total Comments
* Total Engagement
* Average Performance Score

### Visualizations

* Engagement by Post Type
* Performance by Content Theme
* Virality by Post Type
* Time Period Comparison
* Top 10 Posts

### Filters

Users can filter by:

* Brand
* Food Category
* Post Type
* Campaign Type

The **Top 10 Posts** table displays the highest-engagement posts based on total engagement.

---

## 3. Audience & Sentiment

This page focuses on audience behavior and sentiment.

### Key Performance Indicators

* Positive Reactions
* Average Sentiment
* Best Performing Age Group
* Best Performing Region

### Visualizations

* Age Group Engagement
* Gender Engagement
* Regional Performance
* Sentiment Distribution
* Reaction Breakdown
* Device Type Performance
* Weekend vs Weekday Performance

### Filters

Users can filter by:

* Region
* Age Group
* Gender
* Device Type
* Day Type

---

# 🗂️ Dataset

The dashboard uses the following dataset:

```text
food_social_media_data_enhanced.csv
```

The dataset contains social media information such as:

* Post ID
* Brand Name
* Post Type
* Food Category
* Post Date & Time
* Likes
* Shares
* Comments
* Reactions
* Engagement
* Engagement Rate
* Sentiment Score
* Virality Score
* Device Type
* Campaign Type
* Content Theme
* Performance Score
* Audience information

The dashboard loads the CSV using Pandas and converts the `Post_DateTime` column into a datetime format.

---

# 🛠️ Technologies Used

| Technology           | Purpose                       |
| -------------------- | ----------------------------- |
| Python               | Programming language          |
| Streamlit            | Interactive dashboard         |
| Pandas               | Data loading and analysis     |
| Plotly Express       | Interactive visualizations    |
| Plotly Graph Objects | Advanced Plotly functionality |
| CSV                  | Dataset format                |

---

# 📁 Project Structure

```text
food_social_media_3_page_dashboard/
│
├── app.py
│
├── food_social_media_data_enhanced.csv
│
├── requirements.txt
│
└── README.md
```

### `app.py`

Main Streamlit application containing:

* Dashboard navigation
* Filters
* KPI cards
* Data processing
* Interactive charts
* Tables

### `food_social_media_data_enhanced.csv`

Dataset used by the dashboard.

### `requirements.txt`

Contains the Python packages required to run the project.

### `README.md`

Project documentation and setup instructions.

---

# ⚙️ Installation

## Step 1 — Install Python

Install Python on your computer if it is not already installed.

Python 3.11–3.13 is recommended for maximum package compatibility.

Check your Python version:

```bash
python --version
```

---

## Step 2 — Open the Project Folder

Open PowerShell or Command Prompt and navigate to the project folder.

Example:

```powershell
cd D:\food_social_media_3_page_dashboard
```

---

## Step 3 — Install Dependencies

Run:

```powershell
python -m pip install -r requirements.txt
```

If Streamlit is not installed, run:

```powershell
python -m pip install streamlit
```

---

# ▶️ Running the Dashboard

Start the Streamlit application with:

```powershell
python -m streamlit run app.py
```

If you are using a specific Python installation, you can run:

```powershell
C:\Users\ADS\AppData\Local\Python\pythoncore-3.14-64\python.exe -m streamlit run app.py
```

After starting the application, Streamlit will provide a local address, usually:

```text
http://localhost:8501
```

Open that address in your web browser.

---

# 🔧 Important CSV Path Configuration

The recommended project structure keeps the CSV file in the same folder as `app.py`.

The CSV loading code should be:

```python
@st.cache_data
def load_data():
    df = pd.read_csv("food_social_media_data_enhanced.csv")
    df["Post_DateTime"] = pd.to_datetime(
        df["Post_DateTime"],
        errors="coerce"
    )
    return df
```

This makes the project portable and avoids problems caused by hard-coded Windows paths.

---

# 🎛️ Interactive Features

The dashboard provides interactive filtering through the Streamlit sidebar.

When a filter is selected:

1. The dataset is filtered.
2. KPIs are recalculated.
3. Charts are updated.
4. Tables are updated.

If no records match the selected filters, the dashboard displays:

```text
No records match the selected filters.
```

---

# 📈 Key Metrics

### Total Engagement

Total engagement is calculated from:

```text
Likes + Shares + Comments
```

### Engagement Rate

The dashboard displays the average `Engagement_Rate` for the selected records.

### Sentiment Score

The average `Sentiment_Score` is used to understand audience sentiment.

### Virality Score

The average `Virality_Score` is used to evaluate how strongly content spreads.

### Performance Score

The average `Performance_Score` is used to evaluate overall content performance.

---

# 🎯 Possible Use Cases

This dashboard can be used for:

* Social media marketing analysis
* Food brand performance analysis
* Digital marketing projects
* Data analytics projects
* Business intelligence demonstrations
* College projects
* Portfolio projects
* Marketing campaign evaluation
* Social media strategy development

---


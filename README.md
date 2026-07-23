# ☀️ Solar Performance Analytics

A Python-based data analytics project that processes **Performance Ratio (PR)** and **Global Horizontal Irradiance (GHI)** datasets to analyze and visualize solar plant performance.

## Features

- Merge PR and GHI datasets into a consolidated CSV
- Scatter plot of Performance Ratio (PR)
- GHI-based color coding
- 30-day moving average trend line
- Dynamic Target Budget PR with 0.8% annual degradation
- Average PR statistics:
  - Last 7 days
  - Last 30 days
  - Last 60 days
  - Last 90 days
  - Last 365 days
  - Lifetime
- Count and percentage of PR values above the Target Budget
- Optional date-range filtering for visualization

---

## Project Structure

```text
.
├── data/
│   ├── PR/
│   └── GHI/
├── preprocess.py
├── visualization.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Requirements

- Python 3.9+
- pandas
- matplotlib

Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

### 1. Place the input datasets

Store the PR and GHI files inside the `data/` directory.

```text
data/
├── PR/
└── GHI/
```

### 2. Generate the processed dataset

```bash
python preprocess.py
```

This creates:

- `processed_data.csv`

### 3. Generate the visualization

```bash
python visualization.py
```

The visualization script supports an optional start and end date.

Example:

```text
Start date (YYYY-MM-DD):
End date (YYYY-MM-DD):
```

Press **Enter** to use the complete dataset.

---

## Sample Output

The generated visualization includes:

- Performance Ratio (PR) scatter plot
- GHI-based color coding
- 30-day moving average
- Dynamic Target Budget PR
- Average PR statistics
- Percentage of PR values above the Target Budget

> **Sample Visualization**

![Performance Visualization](output-graph.png)

---

## Technologies Used

- Python
- Pandas
- Matplotlib

---

## Notes

- The Target Budget PR is calculated dynamically using a base value of **73.9** with an annual degradation of **0.8%** starting from **2019-07-01**.
- Input datasets are not included in this repository. Place the required datasets inside the `data/` directory before running the project.

---

## Author

**Syed Mohammed Saad**

- GitHub: https://github.com/<your-username>
- LinkedIn: https://www.linkedin.com/in/<your-linkedin-profile>
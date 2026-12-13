# Task 3 – Data Visualization Dashboard

## Project overview
This project demonstrates five visualizations (bar, line, pie, histogram and scatter plot), summary insights, and an interactive Streamlit dashboard with Region, Category and date filters.

## Dataset note (important)
The included `dataset/superstore_demo.csv` is a **synthetic educational demonstration dataset generated for this project**. It is not the official Tableau Sample Superstore file and does not represent real company transactions. If your assignment specifically requires a provided/official dataset, replace this CSV with that file after checking that it has the required columns.

Expected columns: `Order ID`, `Order Date`, `Region`, `Segment`, `Category`, `Sub-Category`, `Quantity`, `Sales`, `Discount`, `Profit`.

## Setup in VS Code (Windows)
1. Extract this ZIP.
2. Open the extracted `Task_3_Data_Visualization` folder in VS Code.
3. Open Terminal → New Terminal.
4. Install libraries:
   `pip install -r requirements.txt`
5. Generate static charts:
   `python main.py`
6. Start the dashboard:
   `streamlit run app.py`
7. Open the local URL shown in the terminal (usually http://localhost:8501).

## Project files
- `main.py`: creates five PNG charts and `charts/insights.txt`.
- `app.py`: interactive Streamlit dashboard.
- `dataset/superstore_demo.csv`: included synthetic sample data.
- `charts/`: generated chart outputs (created by running main.py).
- `Task3_Report.pdf`: project summary and instructions.

## Troubleshooting
- If `streamlit` is not recognized, run `python -m streamlit run app.py`.
- If installation fails, check internet access and Python version (Python 3.10+ recommended).

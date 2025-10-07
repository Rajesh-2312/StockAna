## Stock Analyzer Pro

A Streamlit app for fetching stock data (Alpha Vantage), plotting charts (Plotly), and generating AI suggestions (Gemini).

### Prerequisites
- Python 3.9+
- Pip

### Install and Run (no venv)
```powershell
cd "C:\Users\Rajesh Maroju\OneDrive\Desktop\StockAna"
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
py -m pip install requests
py -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501
```
If the last line fails:
```powershell
python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501
```

### API Keys
Keys are currently hardcoded in `app.py` for demo purposes. Before publishing:
- Rotate the exposed keys
- Move them to environment variables or Streamlit secrets

Example (PowerShell):
```powershell
$env:ALPHA_VANTAGE_KEY="YOUR_KEY"
$env:GOOGLE_AI_KEY="YOUR_KEY"
```
Then in code read from `os.environ`.

### License
MIT

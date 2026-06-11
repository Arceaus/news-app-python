# 📰 News App

A Python command-line application that fetches the latest news headlines using the NewsAPI.

## Features

* Browse news by category
* Displays title, author, source, and URL
* Handles empty responses gracefully
* API key stored securely using a configuration file

## Technologies Used

* Python
* Requests
* NewsAPI

## How to Run

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Create a `config.py` file:

```python
API_KEY = "your_api_key"
```

3. Run the application:

```bash
python main.py
```

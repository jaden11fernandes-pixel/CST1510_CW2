# <Python coursework 2>

<Two sentences: This is a web app I built with Python and Streamlit to pull data from an API, store it in a local database, and make it easy to explore through charts and a simple management page. It is meant for anyone who wants a quick way to view, manage, and ask questions about the dataset using the built-in AI assistant.>

**Data:**(https://disease.sh/v3/covid-19/countries)

## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
streamlit run main.py       # start the app
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your key in it (never upload that file).

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | gets the data from the API |
| `load_data.py` | copies it into the database |
| `main.py`, `pages/` | the Streamlit app |
| `app_model/` | the code: database, users, data, login state, AI |
# VentureMap — ETL and EDA

Programming for AI · Project 1

Our pipeline downloads economic indicators for 25 countries (2015–2024) from the World Bank API, checks every row,
cleans the data with pandas, saves it, and produces charts that explore it. A website on Vercel shows the results.

## What it does

1. **Extract** (`src/extract.py`): calls the World Bank API with `requests` for four indicators (GDP growth, inflation,
   GDP per capita, internet users). It retries failed requests and checks the shape of every answer.
2. **Validate** (`src/validate.py`): a Pydantic model describes one valid row; rows that break the rules are rejected and listed.
3. **Transform** (`src/transform.py`): pandas joins the four indicators into one table with one row per country and year.
4. **Load** (`src/load.py`): saves the table as CSV, JSON and a SQLite database.
5. **Explore** (`src/analysis.py`): summary statistics, missing values and five charts in `reports/charts/`.

Result: 250 country-year rows, saved as `data/venturemap_clean.csv`. Findings are in `reports/eda_summary.txt`.

## Settings in `.env`

The API address is read from a local `.env` file (not uploaded to GitHub). The World Bank API is open and needs no key,
so `.env` holds the API address; a key for another API would be stored there in the same way.

```
copy .env.example .env        (Windows)
cp .env.example .env          (Linux / Mac)
```

## Postman

`postman/VentureMap.postman_collection.json` contains the four requests the pipeline sends. In Postman choose **Import**,
select the file, open a request and press **Send**; each request has tests that check the status and the answer format.

## Run it

```
pip install -r requirements.txt
python -m pytest -q
python main.py
python -m src.analysis
```

## Team

| Student | Roll no. |
|---|---|
| Azwer Ullah Khan | 2025-AI-94 |
| Adan Qasir Abbas | 2025-AI-192 |
| M. Haris | 2025-AI-228 |
| Zainab Irshad | 2025-AI-76 |

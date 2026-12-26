# Tech job listings

How does advertised pay vary with experience and remote work? I joined five tables by job ID, filtered to USD listings with salary bounds and calculated the midpoint of each range.

![Pay, experience and remote work](plot-25.png)

## Reading the numbers

The median advertised midpoint was $87,000 for yearly listings and $25 for hourly listings. These are estimates from posted ranges. The notebook also annualises rates for cross-period plots, so assumptions about hours worked affect those comparisons.

![Remote work by experience](plot-26.png)

## Run locally

Install dependencies with `python -m pip install -r requirements.txt`. Run `python sample.py` for a synthetic join and pay comparison. The example produces different numbers from the original charts.

[The analysis notebook](analysis.ipynb) requires the course files in a local `data` folder, postings1.csv through postings4.csv and postings5.xlsx. The raw data and listing rows are excluded. Open with `jupyter lab` if you have the inputs.

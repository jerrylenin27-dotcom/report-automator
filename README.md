# Report Automator

Reads a CSV file, cleans the place names (trims spaces, lowercases), sums the amounts per place and exports the result to MS Excel.

## Install

```
pip install pandas openpyxl
```

## Usage

```
python clean.py
```

Reads `sales.csv` and writes `report.xlsx`.


## Notes

Empty amounts are replaced with 0 using `fillna(0)`, so the row is kept and the total is unchanged. 
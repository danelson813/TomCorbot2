# TomCorbot/src/main.py

import pandas as pd
import duckdb
from helpers.utils import get_soup

url = "https://en.wikipedia.org/wiki/List_of_United_States_cities_by_population_density"

soup = get_soup(url)

table = soup.find_all("table")[2]
rows = table.find_all("tr")
results = []
for row in rows[1:]:
    cells = [td.text.strip() for td in row]
    result = {
        "Incorporated_Place": cells[1],
        "Metro_area": cells[3],
        "State": cells[5],
        "Population": int(cells[7].replace(",", "")),
        "land_area (sq_miles)": float(cells[9]),
        "land_area (sq.km)": float(cells[11]),
        "density/mi": float(cells[13].replace(",", "")),
        "density/km": float(cells[15].replace(",", "")),
    }
    results.append(result)

df = pd.DataFrame(results)
df.to_csv("data/results.csv", index=False)
conn = duckdb.connect("data/wiki.db")
conn.execute("CREATE OR REPLACE TABLE cities AS SELECT * FROM df;")

# print(conn.sql('SELECT * FROM cities').fetchdf())
q = """
    SELECT Population, State FROM cities
    WHERE State = 'NJ';
"""
print(conn.sql(q).fetchdf())
conn.close()

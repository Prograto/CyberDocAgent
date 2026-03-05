import camelot
import json

tables = camelot.read_pdf("../data/cyber_report.pdf", pages="all")

table_data = []

for t in tables:

    table_data.append({
        "page": t.page,
        "data": t.df.values.tolist()
    })

json.dump(table_data, open("../data/tables.json","w"))

print("Tables extracted")
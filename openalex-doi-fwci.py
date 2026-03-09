import csv
import requests
import time

input_file = 'input.csv'
output_file = 'output_fwci.csv'

def get_fwci_by_doi(doi):
    url = f"https://api.openalex.org/works/https://doi.org/{doi}"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            fwci = data.get("fwci", None)  # ✅ FWCI közvetlenül a gyökérszinten van
            return fwci
        else:
            print(f"⚠️ Hiba ({response.status_code}) DOI: {doi}")
            return None
    except Exception as e:
        print(f"⚠️ Kivétel DOI: {doi} -> {e}")
        return None

# DOI-k beolvasása
with open(input_file, 'r', encoding='utf-8') as infile:
    reader = csv.reader(infile)
    next(reader)  # fejléc átugrása
    dois = [row[0].strip() for row in reader if row]

# Eredmény kiírása CSV-be
with open(output_file, 'w', encoding='utf-8', newline='') as outfile:
    writer = csv.writer(outfile)
    writer.writerow(['DOI', 'FWCI'])

    for doi in dois:
        fwci = get_fwci_by_doi(doi)
        writer.writerow([doi, fwci])
        print(f"✅ {doi} -> FWCI: {fwci}")
        time.sleep(1)  # API kímélése

print(f"\n🎯 Kész: {output_file}")

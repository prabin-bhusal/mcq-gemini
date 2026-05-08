import csv

files = [
    'cee_thermal_expansion.csv',
    'cee_calorimetry.csv',
    'cee_heat_transfer.csv',
    'cee_first_law.csv',
    'cee_second_law.csv',
    'cee_kinetic_theory.csv'
]

output_file = 'final_thermal_cee.csv'
all_rows = []
header = None

for i, f_name in enumerate(files):
    with open(f_name, 'r', newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        file_header = next(reader)
        if i == 0:
            header = file_header
        
        for row in reader:
            all_rows.append(row)

# Re-index IDs
for i, row in enumerate(all_rows):
    row[0] = i + 1

with open(output_file, 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(all_rows)

print(f"Consolidated {len(all_rows)} questions into {output_file}")

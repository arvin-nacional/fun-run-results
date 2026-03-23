import pandas as pd

file_path = r'c:\Users\Owner\Desktop\windsurf\fun run\Kausap Fun Run 2026 Results - updated list.xlsx'

# Read all sheets
df_3k = pd.read_excel(file_path, sheet_name='Kausap Fun Run 3KM Result')
df_5k = pd.read_excel(file_path, sheet_name='Kausap Fun Run 5KM Result')
df_10k = pd.read_excel(file_path, sheet_name='Kausap Fun Run 10KM Result')

# Add category column
df_3k['Category'] = '3K'
df_5k['Category'] = '5K'
df_10k['Category'] = '10K'

# Standardize column names for 10K (it has different structure)
df_10k = df_10k.rename(columns={'Chiptime': 'Chip time'})

# Select and rename columns
df_3k = df_3k[['Bib number', 'Name', 'Gender', 'Category', 'Chip time']]
df_5k = df_5k[['Bib number', 'Name', 'Gender', 'Category', 'Chiptime']].rename(columns={'Chiptime': 'Chip time'})
df_10k = df_10k[['Bib number', 'Name', 'Gender', 'Category', 'Chip time']]

# Combine all dataframes
df_all = pd.concat([df_3k, df_5k, df_10k], ignore_index=True)

print(f'Total runners: {len(df_all)}')
print(f'3K runners: {len(df_3k)}')
print(f'5K runners: {len(df_5k)}')
print(f'10K runners: {len(df_10k)}')

# Add rank per category
df_all['Rank'] = df_all.groupby('Category').cumcount() + 1

# Generate HTML rows
html_rows = []
for idx, row in df_all.iterrows():
    rank = row['Rank']
    bib = int(row['Bib number']) if pd.notna(row['Bib number']) else 'N/A'
    name = row['Name'] if pd.notna(row['Name']) else 'Unknown'
    gender = row['Gender'] if pd.notna(row['Gender']) else 'N/A'
    category = row['Category']
    
    # Handle chip time
    chip_time = row['Chip time']
    if pd.notna(chip_time):
        if isinstance(chip_time, str):
            time_str = chip_time
        else:
            # It's a datetime object
            time_str = chip_time.strftime('%H:%M:%S')
    else:
        time_str = 'N/A'
    
    # Determine rank display
    if rank == 1:
        rank_display = f'<span class="rank rank-1">🥇 {rank}</span>'
    elif rank == 2:
        rank_display = f'<span class="rank rank-2">🥈 {rank}</span>'
    elif rank == 3:
        rank_display = f'<span class="rank rank-3">🥉 {rank}</span>'
    else:
        rank_display = f'<span class="rank">{rank}</span>'
    
    # Gender badge
    gender_class = 'gender-male' if gender == 'Male' else 'gender-female'
    
    html_row = f'''                    <tr data-category="{category}" data-gender="{gender}">
                        <td class="center">{rank_display}</td>
                        <td class="runner-name">{name}</td>
                        <td class="center"><span class="bib-number">{bib}</span></td>
                        <td class="center"><span class="gender-badge {gender_class}">{gender}</span></td>
                        <td class="center">{category}</td>
                        <td class="center"><span class="time">{time_str}</span></td>
                    </tr>'''
    html_rows.append(html_row)

# Write to file
output_file = r'c:\Users\Owner\Desktop\windsurf\fun run\table_rows.txt'
with open(output_file, 'w', encoding='utf-8') as f:
    f.write('\n'.join(html_rows))

print(f'\nHTML rows written to: {output_file}')
print(f'Total rows generated: {len(html_rows)}')

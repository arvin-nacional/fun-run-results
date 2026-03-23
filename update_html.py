import re

# Read the table rows
with open(r'c:\Users\Owner\Desktop\windsurf\fun run\table_rows.txt', 'r', encoding='utf-8') as f:
    table_rows = f.read()

# Read the current HTML file
with open(r'c:\Users\Owner\Desktop\windsurf\fun run\race-results.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

# Update statistics
html_content = html_content.replace('<div class="stat-number">850+</div>', '<div class="stat-number">1,077</div>')

# Find and replace the tbody content
# Pattern to match everything between <tbody id="resultsBody"> and </tbody>
pattern = r'(<tbody id="resultsBody">)(.*?)(</tbody>)'

replacement = r'\1\n' + table_rows + r'\n                \3'

html_content = re.sub(pattern, replacement, html_content, flags=re.DOTALL)

# Write the updated HTML
with open(r'c:\Users\Owner\Desktop\windsurf\fun run\race-results.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print('Successfully updated race-results.html with all 1,077 race results!')
print('Statistics updated: 1,077 total runners')
print('- 3K: 323 runners')
print('- 5K: 424 runners')
print('- 10K: 330 runners')

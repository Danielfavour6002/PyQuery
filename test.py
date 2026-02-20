#     def _build_condition(self, condition_str):
#         """
#         Convert a condition string into a lambda function
#         ['age > 25', 'city' = 'nyc']
#         Example:
#             "age > 25" → lambda row: row['age'] > 25
#             "city = 'NYC'" → lambda row: row['city'] == 'NYC'
#         """
#         # TODO: Parse condition and create lambda
#         # Handle operators: >, <, >=, <=, =, !=
#         # Handle string values vs numeric values
#         for cond in condition_str:
#             operations_list = [
#                 {"operator"}
#             ]
#         lambda_func = lambda row : row[col] operator val

import re

data = ['age > 25', "city = 'nyc'", 'price <= 100.50']

# Regex Breakdown:
# (?P<key>\w+)       -> Group "key": matches the field name
# \s*(?P<op>[<>=]+)\s* -> Group "op": matches operators like >, <, =, >=
# ['"]?(?P<val>[^'"]+)['"]? -> Group "val": matches the value, stripping quotes
pattern = r"(?P<key>\w+)\s*(?P<op>[<>=]+)\s*['\"]?(?P<val>[^'\"]+)['\"]?"

parsed_results = []

for item in data:
    match = re.search(pattern, item)
    if match:
        # Extracting into a clean dictionary
        parts = match.groupdict()
        # Optional: Clean trailing spaces from the value
        parts['val'] = parts['val'].strip()
        parsed_results.append(parts)

# Print the breakdown
for entry in parsed_results:
    print(f"Field: {entry['key']} | Op: {entry['op']} | Value: {entry['val']}")
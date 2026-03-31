with open('C:\\Kavan\\disaster_prediction_django\\apps\\disaster\\views.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    if \"Please correct the errors below.\" in line:
        insert_idx = i + 1
        break

new_lines = []
new_lines.extend(lines[:insert_idx])
new_lines.append('\n')
new_lines.append('    context = {\n')
new_lines.append('        \"form\": form,\n')
new_lines.append('        \"models\": models,\n')
new_lines.append('    }\n')
new_lines.append('    return render(request, \"disaster/prediction.html\", context)\n')
new_lines.append('\n')
new_lines.append('\n')
new_lines.append('def prediction_detail(request, pk):\n')
new_lines.append('    \"\"\"View prediction details and render interactive map\"\"\"\n')
new_lines.append('    prediction = get_object_or_404(Prediction, pk=pk)\n')

new_lines.extend(lines[insert_idx:])

with open('C:\\Kavan\\disaster_prediction_django\\apps\\disaster\\views.py', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

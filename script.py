import glob
import re

files = glob.glob('c:/Kavan/disaster_prediction_django/apps/disaster/templates/disaster/*.html')
for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        data = file.read()
    
    # Remove old inline card styles
    data = re.sub(r' style=\"border: none; box-shadow: 0 [^;]+; border-radius: 12px;?[^i\"]*\"', '', data)
    
    # Remove old inline badge styles with template tags
    data = re.sub(r' style=\"background:[^\"]+\"', '', data)

    # Make risk badges look better 
    data = data.replace('class=\"badge\"', 'class=\"badge bg-primary text-white\"')
    
    with open(f, 'w', encoding='utf-8') as file:
        file.write(data)
print('Updated all templates natively')

import os

def replace_in_files(dir_path, replacements):
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            if file.endswith(('.html', '.py', '.js', '.css')):
                path = os.path.join(root, file)
                try:
                    with open(path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    changed = False
                    for old, new in replacements.items():
                        if old in content:
                            content = content.replace(old, new)
                            changed = True
                            
                    if changed:
                        with open(path, 'w', encoding='utf-8') as f:
                            f.write(content)
                except Exception as e:
                    pass

replacements = {
    'Корочки.есть': 'Учусь.РФ',
    'KorokNET': 'Учусь.РФ'
}
replace_in_files('main/templates/main', replacements)
replace_in_files('main/forms.py', replacements)
replace_in_files('main/views.py', replacements)

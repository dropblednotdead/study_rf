import os

def replace_in_files(dir_path, old, new):
    for root, dirs, files in os.walk(dir_path):
        for file in files:
            if file.endswith(('.py', '.html', '.js', '.css')):
                path = os.path.join(root, file)
                try:
                    with open(path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    if old in content:
                        content = content.replace(old, new)
                        with open(path, 'w', encoding='utf-8') as f:
                            f.write(content)
                except Exception as e:
                    # try with cp1251 if utf-8 fails
                    try:
                        with open(path, 'r', encoding='cp1251') as f:
                            content = f.read()
                        if old in content:
                            content = content.replace(old, new)
                            with open(path, 'w', encoding='cp1251') as f:
                                f.write(content)
                    except Exception as e2:
                        print(f"Error processing {path}: {e2}")

replace_in_files('main', 'korok_net_app', 'main')

import os
import re
import shutil

static_dir = os.path.abspath('static')
template_dir = os.path.abspath('templates')
views_path = os.path.abspath('store/views.py')

# List all files in static
existing_static_files = set()
for root, dirs, files in os.walk(static_dir):
    for f in files:
        rel = os.path.relpath(os.path.join(root, f), static_dir).replace('\\', '/')
        existing_static_files.add(rel)

print(f"Total existing static files: {len(existing_static_files)}")

# If cafe_dining_interior.png doesn't exist, let's copy cafe_interior_1.png or cafe_interior_2.png
store_dir = os.path.join(static_dir, 'images', 'store')
cafe_1 = os.path.join(store_dir, 'cafe_interior_1.png')
cafe_2 = os.path.join(store_dir, 'cafe_interior_2.png')
cafe_dining = os.path.join(store_dir, 'cafe_dining_interior.png')

if os.path.exists(cafe_1) and not os.path.exists(cafe_dining):
    shutil.copyfile(cafe_1, cafe_dining)
    print("Created static/images/store/cafe_dining_interior.png from cafe_interior_1.png")
    existing_static_files.add('images/store/cafe_dining_interior.png')

# Check templates
missing = []
for root, dirs, files in os.walk(template_dir):
    for f in files:
        if f.endswith('.html'):
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8') as file:
                content = file.read()
                matches = re.findall(r"{% static ['\"]([^'\"]+)['\"] %}", content)
                for m in matches:
                    if not m.startswith('css/') and not m.startswith('js/') and m not in existing_static_files:
                        missing.append((os.path.relpath(p), m))

# Check views
with open(views_path, 'r', encoding='utf-8') as file:
    content = file.read()
    matches = re.findall(r"['\"](images/[^'\"]+)['\"]", content)
    for m in matches:
        if m not in existing_static_files:
            missing.append(('store/views.py', m))

print("Missing image references:", missing)

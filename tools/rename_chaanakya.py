import os
import io

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

# Text replacements (order matters)
replacements = [
    ("J.A.R.V.I.S", "C.H.A.N.A.K.Y.A"),
    ("J.A.R.V.I.S.", "C.H.A.N.A.K.Y.A."),
    ("JARVIS", "CHANAKYA"),
    ("Jarvis", "Chanakya"),
    ("jarvis", "chanakya"),
    ("com.jarvis", "com.chanakya"),
    ("jarvis.ico", "chanakya.ico"),
]

# File extensions to skip as binary
binary_exts = {'.png', '.jpg', '.jpeg', '.gif', '.ico', '.ico', '.pyc', '.pkl', '.db', '.sqlite', '.pdf', '.exe', '.dll'}

def is_binary_file(path):
    _, ext = os.path.splitext(path)
    return ext.lower() in binary_exts

def replace_in_file(path):
    try:
        with io.open(path, 'r', encoding='utf-8') as f:
            data = f.read()
    except Exception:
        try:
            with io.open(path, 'r', encoding='latin-1') as f:
                data = f.read()
        except Exception:
            return False

    new = data
    for old, newv in replacements:
        if old in new:
            new = new.replace(old, newv)

    if new != data:
        with io.open(path, 'w', encoding='utf-8') as f:
            f.write(new)
        return True
    return False

changed_files = []
renamed_paths = []

for dirpath, dirnames, filenames in os.walk(ROOT, topdown=False):
    # rename files
    for name in filenames:
        if 'jarvis' in name.lower():
            old_path = os.path.join(dirpath, name)
            new_name = name
            new_name = new_name.replace('jarvis', 'chanakya')
            new_name = new_name.replace('Jarvis', 'Chanakya')
            new_name = new_name.replace('JARVIS', 'CHANAKYA')
            new_path = os.path.join(dirpath, new_name)
            try:
                os.rename(old_path, new_path)
                renamed_paths.append((old_path, new_path))
            except Exception as e:
                print(f"Failed to rename {old_path}: {e}")

    # replace in files
    for name in filenames:
        path = os.path.join(dirpath, name)
        if is_binary_file(path):
            continue
        try:
            if replace_in_file(path):
                changed_files.append(path)
        except Exception as e:
            print(f"Skipping {path}: {e}")

    # rename directories
    for name in dirnames:
        if 'jarvis' in name.lower():
            old_dir = os.path.join(dirpath, name)
            new_dir_name = name
            new_dir_name = new_dir_name.replace('jarvis', 'chanakya')
            new_dir_name = new_dir_name.replace('Jarvis', 'Chanakya')
            new_dir_name = new_dir_name.replace('JARVIS', 'CHANAKYA')
            new_dir = os.path.join(dirpath, new_dir_name)
            try:
                os.rename(old_dir, new_dir)
                renamed_paths.append((old_dir, new_dir))
            except Exception as e:
                print(f"Failed to rename dir {old_dir}: {e}")

print('Replacements complete.')
print('Files changed:', len(changed_files))
print('Files renamed:', len(renamed_paths))
for a,b in renamed_paths[:50]:
    print(a, '->', b)

# Summary exit code
if changed_files or renamed_paths:
    exit(0)
else:
    exit(0)

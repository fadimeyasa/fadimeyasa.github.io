
import os
import zipfile
import shutil
import tempfile

BASE_DIR = os.getcwd()
MATERIALS_DIR = os.path.join(BASE_DIR, 'materyal')
FILES_DIR = os.path.join(BASE_DIR, 'files')
TEMPLATE_ZIP = os.path.join(FILES_DIR, 'default.zip')
ZIPS_DIR = os.path.join(BASE_DIR, 'zips')

def create_zips():
    if not os.path.exists(ZIPS_DIR):
        os.makedirs(ZIPS_DIR)

    # Walk through material directories
    # Assuming structure: materyal/DATE/TYPE/
    for root, dirs, files in os.walk(MATERIALS_DIR):
        # Check if this directory contains an index.html, treating it as a material unit
        if 'index.html' in files:
            # Determine material name from folder name
            material_name = os.path.basename(root)
            print(f"Processing: {material_name}")

            # Create a temporary directory
            with tempfile.TemporaryDirectory() as temp_dir:
                # 1. Extract default.zip to temp_dir
                if os.path.exists(TEMPLATE_ZIP):
                    with zipfile.ZipFile(TEMPLATE_ZIP, 'r') as zip_ref:
                        zip_ref.extractall(temp_dir)
                else:
                    print(f"Warning: {TEMPLATE_ZIP} not found.")
                    continue

                # 2. Copy material files to temp_dir (overwriting)
                for item in os.listdir(root):
                    s = os.path.join(root, item)
                    d = os.path.join(temp_dir, item)
                    if os.path.isdir(s):
                        # shutil.copytree(s, d, dirs_exist_ok=True) 
                        # Python 3.8+ supports dirs_exist_ok
                        # If not supported, we need a recursive copy
                        copy_tree(s, d)
                    else:
                        shutil.copy2(s, d)

                # 3. Zip temp_dir to ZIPS_DIR/{material_name}.zip
                output_zip = os.path.join(ZIPS_DIR, f"{material_name}.zip")
                with zipfile.ZipFile(output_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
                    for foldername, subfolders, filenames in os.walk(temp_dir):
                        for filename in filenames:
                            file_path = os.path.join(foldername, filename)
                            # Rel path inside zip
                            arcname = os.path.relpath(file_path, temp_dir)
                            zipf.write(file_path, arcname)
                
                print(f"Created: {output_zip}")

def copy_tree(src, dst):
    if not os.path.exists(dst):
        os.makedirs(dst)
    for item in os.listdir(src):
        s = os.path.join(src, item)
        d = os.path.join(dst, item)
        if os.path.isdir(s):
            copy_tree(s, d)
        else:
            shutil.copy2(s, d)

if __name__ == "__main__":
    create_zips()

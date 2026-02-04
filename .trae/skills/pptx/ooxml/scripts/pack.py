import sys
import zipfile
import os

def pack(input_dir, pptx_file):
    """Packs a directory into a PPTX (ZIP) file."""
    if not os.path.exists(input_dir):
        print(f"Error: Directory '{input_dir}' not found.")
        return

    try:
        with zipfile.ZipFile(pptx_file, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(input_dir):
                for file in files:
                    file_path = os.path.join(root, file)
                    # Archive name should be relative to input_dir
                    archive_name = os.path.relpath(file_path, input_dir)
                    zipf.write(file_path, archive_name)
        print(f"Successfully packed '{input_dir}' into '{pptx_file}'")
    except Exception as e:
        print(f"Error packing file: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python pack.py <input_dir> <pptx_file>")
    else:
        pack(sys.argv[1], sys.argv[2])

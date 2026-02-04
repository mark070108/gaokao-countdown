import sys
import zipfile
import os

def unpack(pptx_file, output_dir):
    """Unpacks a PPTX (ZIP) file to the specified directory."""
    if not os.path.exists(pptx_file):
        print(f"Error: File '{pptx_file}' not found.")
        return

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    try:
        with zipfile.ZipFile(pptx_file, 'r') as zip_ref:
            zip_ref.extractall(output_dir)
        print(f"Successfully unpacked '{pptx_file}' to '{output_dir}'")
    except zipfile.BadZipFile:
        print(f"Error: '{pptx_file}' is not a valid zip file.")
    except Exception as e:
        print(f"Error unpacking file: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python unpack.py <pptx_file> <output_dir>")
    else:
        unpack(sys.argv[1], sys.argv[2])

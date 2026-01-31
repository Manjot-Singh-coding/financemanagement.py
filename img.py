import os
current_file_name = "admin_16_10_44_2024_02_05_dlib-19.22.99-cp39-cp39-win_amd64 (1).whl"
new_file_name = "dlib-19.22.99-cp39-cp39-win_amd64.whl"
try:
    os.rename(current_file_name, new_file_name)
    print(f"File '{current_file_name}' renamed to '{new_file_name}' successfully.")
except FileNotFoundError:
    print(f"Error: File '{current_file_name}' not found.")
except OSError as e:
    print(f"Error renaming file: {e}")
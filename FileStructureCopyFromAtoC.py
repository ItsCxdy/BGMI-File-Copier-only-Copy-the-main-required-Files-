import os

def create_file_structure(base_folder, output_folder):
    """
    Creates empty files in output_folder (C) with the same
    structure and file names as base_folder (A).
    """
    for root, dirs, files in os.walk(base_folder):
        for file in files:
            # Relative path of file inside A
            rel_path = os.path.relpath(os.path.join(root, file), base_folder)

            # Destination file inside C
            dest_file = os.path.join(output_folder, rel_path)

            # Ensure folder exists
            os.makedirs(os.path.dirname(dest_file), exist_ok=True)

            # Create empty file with same name
            with open(dest_file, 'w') as f:
                pass  

            print(f"Created: {dest_file}")


if __name__ == "__main__":
    # Get current script location
    script_dir = os.path.dirname(os.path.abspath(__file__))

    # Define A and C dynamically
    folder_A = os.path.join(script_dir, "Folder A")
    folder_C = os.path.join(script_dir, "Folder C")

    if not os.path.exists(folder_A):
        print("❌ Folder A not found!")
    else:
        print(f"Using Folder A: {folder_A}")
        print(f"Using Folder C: {folder_C}")
        create_file_structure(folder_A, folder_C)

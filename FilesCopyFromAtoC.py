import os
import shutil

def copy_files_based_on_A(base_folder, source_folder, output_folder):
    """
    Copies files from source_folder (B) into output_folder (C),
    but only if the same relative file exists in base_folder (A).
    """
    for root, dirs, files in os.walk(source_folder):  # Walk through B
        for file in files:
            # Relative path based on B
            rel_path = os.path.relpath(os.path.join(root, file), source_folder)

            # File locations
            base_file = os.path.join(base_folder, rel_path)      # In A
            source_file = os.path.join(source_folder, rel_path)  # In B
            dest_file = os.path.join(output_folder, rel_path)    # In C

            if os.path.exists(base_file):  # Check if same file exists in A
                os.makedirs(os.path.dirname(dest_file), exist_ok=True)
                shutil.copy2(source_file, dest_file)
                print(f"✅ Copied: {rel_path}")
            else:
                print(f"❌ Skipped (not in A): {rel_path}")


if __name__ == "__main__":
    # Get current script directory
    script_dir = os.path.dirname(os.path.abspath(__file__))

    # Define folders dynamically
    folder_A = os.path.join(script_dir, "Folder A")  # Base reference
    folder_B = os.path.join(script_dir, "Folder B")  # Source
    folder_C = os.path.join(script_dir, "Folder C")  # Output

    # Auto-create Folder C if it doesn’t exist
    if not os.path.exists(folder_C):
        os.makedirs(folder_C, exist_ok=True)
        print(f"📂 Created output folder: {folder_C}")

    # Check for Folder A & B existence
    if not os.path.exists(folder_A):
        print("❌ Folder A not found!")
    elif not os.path.exists(folder_B):
        print("❌ Folder B not found!")
    else:
        print(f"Using Folder A: {folder_A}")
        print(f"Using Folder B: {folder_B}")
        print(f"Using Folder C: {folder_C}")
        copy_files_based_on_A(folder_A, folder_B, folder_C)

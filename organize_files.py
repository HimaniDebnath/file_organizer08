import os
import shutil
import sys

def organize_files(directory_path):
    """
    Organizes files in the specified directory into subfolders based on file type.
    """
    if not os.path.exists(directory_path):
        print(f"Error: Directory '{directory_path}' not found.")
        return

    # Define file type mappings
    file_types = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".tiff", ".ico"],
        "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".xls", ".pptx", ".ppt", ".csv", ".md"],
        "Audio": [".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a"],
        "Video": [".mp4", ".mkv", ".mov", ".avi", ".flv", ".wmv", ".webm"],
        "Archives": [".zip", ".rar", ".tar", ".gz", ".7z"],
        "Executables": [".exe", ".msi", ".bat", ".sh", ".app", ".dmg"],
        "Code": [".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".h", ".json", ".xml", ".yaml", ".yml"],
    }

    # Reverse mapping for easier lookup
    extension_map = {}
    for folder, extensions in file_types.items():
        for ext in extensions:
            extension_map[ext] = folder

    # Create an "Others" category for unclassified files
    
    print(f"Organizing files in: {directory_path}...")

    try:
        for filename in os.listdir(directory_path):
            file_path = os.path.join(directory_path, filename)

            # Skip directories
            if os.path.isdir(file_path):
                continue
            
            # Skip this script if it's in the same folder
            if filename == os.path.basename(__file__):
                continue

            # Get file extension
            _, extension = os.path.splitext(filename)
            extension = extension.lower()

            # Determine destination folder
            destination_folder = extension_map.get(extension, "Others")
            destination_path = os.path.join(directory_path, destination_folder)

            # Create destination folder if it doesn't exist
            if not os.path.exists(destination_path):
                os.makedirs(destination_path)
                print(f"Created folder: {destination_folder}")

            # Move file
            new_file_path = os.path.join(destination_path, filename)
            
            # Handle duplicate filenames
            if os.path.exists(new_file_path):
                base, ext = os.path.splitext(filename)
                counter = 1
                while os.path.exists(new_file_path):
                    new_filename = f"{base}_{counter}{ext}"
                    new_file_path = os.path.join(destination_path, new_filename)
                    counter += 1
                print(f"File exists, renaming to: {os.path.basename(new_file_path)}")

            shutil.move(file_path, new_file_path)
            print(f"Moved: {filename} -> {destination_folder}/")

        print("Organization complete!")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        target_dir = sys.argv[1]
    else:
        # Default to current directory if no argument provided
        target_dir = os.getcwd()
    
    organize_files(target_dir)

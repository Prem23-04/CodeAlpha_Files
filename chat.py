import shutil

# Source file path (where your file is now)
source_file = r"C:/Users/Sandip Manilal Patel/OneDrive/Desktop/codealpha/photo_2.jpeg"

# Destination folder (where you want the file to go)
destination_folder = r"C:/Users/Sandip Manilal Patel/OneDrive/Desktop/otp/photo_2.jpeg"

# Move file
shutil.move(source_file, destination_folder)

print("✅ File moved successfully!")

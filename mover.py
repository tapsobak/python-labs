# Write a script that moves all files with the .png extension
# from one folder to another

# Import pathlib
from pathlib import Path

# Find the path to my Desktop
desktop = Path("/Users/nassertapsoba/Desktop/")
# Create a new folder
new_folder = Path("/Users/nassertapsoba/Desktop/shots")
new_folder.mkdir(exist_ok=True)

# Filter for screenshots only
for filepath in desktop.iterdir():
    if filepath.suffix == ".png":
        print(filepath.name)

# Create a new path for each file
for filepath in desktop.iterdir():
    if filepath.suffix == ".png":
        new_path = new_folder.joinpath(filepath.name)
        filepath.replace(new_path) # Move the screenshot there

for filepath in new_folder.iterdir():
    print(filepath.name)


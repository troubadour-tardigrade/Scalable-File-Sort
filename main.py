import os
import shutil

cwd = os.getcwd()
file_types = ['jpg','jpeg','CR2'] # Array of file types to separate


try:
    os.mkdir(os.path.join(cwd,"Files"))
except FileExistsError:
    pass

files = os.path.join(cwd ,"Files")

try:
    for file_type in file_types:
        # Create unique folder based on file types defined on line 5
        os.mkdir(os.path.join(files,file_type))
except FileExistsError:
    pass

# Extract file extension from all files in current working directory (cwd)
for root, _, file in os.walk(files):
    for filename in file:
        source = os.path.join(root, filename)
        extension_start = False
        extension_length = 0
        for i, letter in enumerate(filename):
            if letter == ".":   # Any characters after the . is assumed to be the file type
                extension_start = True
                continue
            # Once it is determined the following letters are file extensions, raise the flag and start counting the number of 
            # characters
            elif extension_start:   
                extension_length+=1
                continue
            else:
                pass
        # Isolate file extension from rest of the file path and force extension to lower case
        extension = filename[-extension_length:].lower()        
        
        
        dest = os.path.join(root, extension, filename)
        
        try:
            shutil.move(source,dest)
        except FileNotFoundError:
            print(f"Error moving {source} to {dest}.\n")
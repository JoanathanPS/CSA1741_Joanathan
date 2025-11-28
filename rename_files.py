import os

def rename_files():
    files = os.listdir('.')
    for filename in files:
        if filename.startswith('exp') and filename[3].isdigit():
            # Extract the number part
            parts = filename.split('_')
            number_part = parts[0][3:] # '1' from 'exp1'
            
            if number_part.isdigit() and len(number_part) == 1:
                new_prefix = f"exp0{number_part}"
                new_filename = new_prefix + "_" + "_".join(parts[1:])
                print(f"Renaming {filename} to {new_filename}")
                os.rename(filename, new_filename)

if __name__ == "__main__":
    rename_files()

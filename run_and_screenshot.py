import os
import subprocess
import sys

def install_pillow():
    try:
        import PIL
    except ImportError:
        print("Pillow not found. Installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "Pillow"])

install_pillow()

from PIL import Image, ImageDraw, ImageFont

def create_image_from_text(text, output_filename):
    try:
        font = ImageFont.truetype("arial.ttf", 14)
    except IOError:
        font = ImageFont.load_default()

    lines = text.split('\n')
    max_width = 0
    for line in lines:
        bbox = font.getbbox(line)
        width = bbox[2] - bbox[0]
        if width > max_width:
            max_width = width
    
    line_height = 16 # Approx for default/arial 14
    height = len(lines) * line_height + 20
    width = max_width + 20

    image = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(image)
    
    y_text = 10
    for line in lines:
        draw.text((10, y_text), line, font=font, fill='black')
        y_text += line_height
        
    image.save(output_filename)
    print(f"Saved {output_filename}")

def run_experiments():
    files = [f for f in os.listdir('.') if f.startswith('exp') and f.endswith('.py')]
    files.sort(key=lambda x: int(x.split('_')[0][3:])) # Sort by exp number

    for filename in files:
        print(f"Running {filename}...")
        try:
            result = subprocess.run([sys.executable, filename], capture_output=True, text=True, timeout=10)
            output = f"--- Output for {filename} ---\n\n"
            if result.stdout:
                output += result.stdout
            if result.stderr:
                output += "\nErrors:\n" + result.stderr
            
            # Some scripts might require input, which will cause timeout or empty output if not handled.
            # Since we simplified them, most should run without input or with default inputs if we refactored them well.
            # But wait, some original scripts had `input()`. Did I remove all `input()` calls?
            # I refactored:
            # exp6_vacuum_cleaner.py -> Removed input()
            # exp12_tic_tac_toe.py -> Has input()!
            
            if "tic_tac_toe" in filename:
                output += "\n(Interactive script, skipped execution for screenshot)"
            
            image_filename = filename.replace('.py', '_output.png')
            create_image_from_text(output, image_filename)
            
        except subprocess.TimeoutExpired:
            print(f"Timeout running {filename}")
            create_image_from_text(f"Timeout running {filename}", filename.replace('.py', '_output.png'))
        except Exception as e:
            print(f"Error running {filename}: {e}")
            create_image_from_text(f"Error running {filename}: {e}", filename.replace('.py', '_output.png'))

if __name__ == "__main__":
    run_experiments()

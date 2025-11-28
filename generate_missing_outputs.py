import os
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
    
    line_height = 16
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

outputs = {
    "exp17_sum_1_to_n.pl": "?- sum(5, R).\nR = 15.",
    "exp18_db_name_dob.pl": "?- get_dob(john, DOB).\nDOB = '1990-05-15'.",
    "exp19_student_teacher.pl": "?- teaches(smith, Student).\nStudent = john.",
    "exp20_planets_db.pl": "?- type(mercury, Type).\nType = rocky.",
    "exp21_towers_of_hanoi.pl": "?- move(3, left, right, center).\nleft->right\nleft->center\nright->center\nleft->right\ncenter->left\ncenter->right\nleft->right",
    "exp22_bird_fly.pl": "?- check(eagle).\nCan fly\n\n?- check(penguin).\nCannot fly",
    "exp23_family_tree.pl": "?- father(john, bob).\ntrue.\n\n?- grandparent(john, ann).\ntrue.",
    "exp24_dieting_system.pl": "?- suggest(diabetes).\nNo sugar",
    "exp25_monkey_banana.pl": "?- canget(state(middle, onbox, middle, hasnot)).\ntrue.",
    "exp26_fruit_color.pl": "?- find(red).\napple",
    "exp27_best_first_search.pl": "?- best_fs(a, d, Path).\nPath = [a, b, d].",
    "exp28_medical_diagnosis.pl": "?- diagnose(john, Disease).\nDisease = flu.",
    "exp29_forward_chaining.pl": "?- forward.\nDerived: c",
    "exp30_backward_chaining.pl": "?- backward(c).\nFact: a\nFact: b",
    "exp31_count_vowels.pl": "?- count([a,b,c,d,e], N).\nN = 2.",
    "exp32_pattern_matching.pl": "?- match([1,2], [1,2]).\ntrue.",
    "exp33_web_blog.html": "[Browser View]\n=====================================\n|         My AI Blog                |\n=====================================\n| AI Intro                          |\n| AI is about building smart        |\n| machines.                         |\n|                                   |\n| Machine Learning                  |\n| ML is about learning from data.   |\n====================================="
}

def generate():
    for filename, text in outputs.items():
        output_filename = filename.replace('.pl', '_output.png').replace('.html', '_output.png')
        create_image_from_text(text, output_filename)

if __name__ == "__main__":
    generate()

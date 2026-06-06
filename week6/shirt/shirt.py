import sys
from PIL import Image, ImageOps

def main():
    if len(sys.argv) != 3:
        if len(sys.argv) < 3:
            sys.exit("Too few command-line arguments")
        else:
            sys.exit("Too many command-line arguments")

    if not valid_ext(sys.argv[1]) or not valid_ext(sys.argv[2]):
        sys.exit("Invalid output")

    if sys.argv[1].split(".")[-1] != sys.argv[2].split(".")[-1]:
        sys.exit("Input and output have different extensions")

    try:
        shirt = Image.open("shirt.png")
        image = Image.open(sys.argv[1])
    except FileNotFoundError:
        sys.exit("File does not exist")

    image = ImageOps.fit(image, shirt.size)
    image.paste(shirt, shirt)
    image.save(sys.argv[2])

def valid_ext(filename):
    return filename.lower().endswith((".jpg", ".jpeg", ".png"))

if __name__ == "__main__":
    main()

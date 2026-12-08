
import pencilart

print("Welcome to PencilArt!")

image_path = input("Enter your image path: ")

try:
    result = pencilart.sketch(image_path)

    print("Pencil sketch created successfully!")
    print("Saved location:", result)

except FileNotFoundError as error:
    print(error)

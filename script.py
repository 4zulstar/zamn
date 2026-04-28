from PIL import Image

print('How old are you?')
print('Type your age: ')

while True:
    try:
        age = int(input())
        if age > 0:
            break
        else:
            print("Try again, silly!:")
    except ValueError:
        print("Try again, silly!:")

if age < 18:
    img = Image.open("zamn.jpg")
    img.show()
else:
    print("You're expired lol 💀")

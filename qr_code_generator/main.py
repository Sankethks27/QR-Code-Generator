import os
import qrcode

url = input("Enter your url: ")
filename = input("Filename you want to save it as: ")

if not filename.endswith(".png"):
    filename += ".png"

# Get the folder where main.py is located
folder = os.path.dirname(os.path.abspath(__file__))
filepath = os.path.join(folder, filename)

img = qrcode.make(url)
img.save(filepath)

print("QR code saved at:", filepath)
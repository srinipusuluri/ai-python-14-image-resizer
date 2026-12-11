#!pip install Pillow  # remove comment to install in case you get an error
from google.colab import files  # Colab upload/download helpers
from PIL import Image  # Pillow image-processing class
uploaded = files.upload()  # Upload an image
filename = next(iter(uploaded))  # Get the first uploaded filename
picture = Image.open(filename)  # Open image
picture.thumbnail((500, 500))  # Resize while keeping aspect ratio
output_name = "resized_" + filename  # Build output filename
picture.save(output_name)  # Save resized image
files.download(output_name)  # Download resized image

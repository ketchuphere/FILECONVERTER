#pip install pdf2image in terminal to install the library
# Also download poppler from http://blog.alivate.com.au/poppler-windows/ and set the path in the code below


from pdf2image import convert_from_path

old_file = convert_from_path("old.pdf",poppler_path=r"") #Converts PDF to list of images and mention the path of poppler in the poppler_path.

for i in range(len(old_file)):
    old_file[i].save("page"+ str(i) +".jpg","JPEG") #Saves each page as a jpg file
print("Conversion completed!")


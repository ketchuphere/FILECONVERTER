#install pdf2docx using pip install pdf2docx in terminal

from pdf2docx import Converter

old_file = "old.pdf"
new_file = "new.docx"

obj = Converter(old_file)
obj.convert(new_file, start=0, end=None)
obj.close()
print("Conversion completed!")


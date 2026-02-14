from pypdf import PdfWriter

merger = PdfWriter()

pdfs = []

# ask the user for the number of pdfs to merge
num_pdfs = int(input("How many pdfs do you want to merge?\n "))

for i in range(0, num_pdfs):
    pdf_filename = input(f"Enter the filename of pdf {i + 1}: ")
    pdfs.append(pdf_filename)

# merge the pdfs
for pdf in pdfs:
    merger.append(pdf)

merger.write("merged-pdf.pdf")
merger.close()
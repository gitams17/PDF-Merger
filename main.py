import PyPDF2

pdfiles = ["sample.pdf", "sample1.pdf", "Sample-pdf.pdf"]

merger = PyPDF2.PdfMerger()
for filename in pdfiles:
    pdfile = open(filename, 'rb')
    pdfReader = PyPDF2.PdfReader(pdfile)
    merger.append(pdfReader)
pdfile.close()
merger.write('output.pdf')
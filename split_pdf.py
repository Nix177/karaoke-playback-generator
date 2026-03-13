import fitz

doc = fitz.open('CharlieChaplin_s1_pC_78H 2.pdf')
doc.delete_page(1)
doc.save('CharlieChaplin_page1.pdf')
print("Saved page 1")

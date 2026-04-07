import fitz  # PyMuPDF
import glob
import os

pdf_files = glob.glob("*.pdf")

for pdf_file in pdf_files:
    src = None
    doc = None
    try:
        src = fitz.open(pdf_file)
        doc = fitz.open()

        for page in src:
            # Find midten af siden
            mid_y = page.rect.height / 2

            # Definer øvre og nedre rektangel
            top_rect = fitz.Rect(0, 0, page.rect.width, mid_y)
            bottom_rect = fitz.Rect(0, mid_y, page.rect.width, page.rect.height)

            # Opret to nye sider i det nye dokument
            for rect in [top_rect, bottom_rect]:
                new_page = doc.new_page(width=page.rect.width, height=mid_y)
                new_page.show_pdf_page(new_page.rect, src, page.number, clip=rect)
                new_page.set_rotation(270)

        base = os.path.splitext(pdf_file)[0]
        output_name = f"{base}_split.pdf"
        doc.save(output_name)
        print(f"Saved: {output_name}")
    except Exception as e:
        print(f"Error processing '{pdf_file}': {e}")
    finally:
        if doc is not None:
            doc.close()
        if src is not None:
            src.close()

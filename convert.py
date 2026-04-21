import fitz  # PyMuPDF
from PIL import Image
import io
import zipfile

def process_universal_zip(zip_buffer):
    """
    Processes a ZIP from a memory buffer and returns a single merged PDF buffer.
    """
    main_doc = fitz.open()  # Create a new empty PDF in memory

    with zipfile.ZipFile(zip_buffer) as z:
        # Sort files to ensure 01.jpg comes before 02.pdf
        file_list = sorted(z.namelist())
        
        for file_name in file_list:
            if file_name.startswith('__MACOSX') or file_name.endswith('/'):
                continue
                
            file_data = z.read(file_name)
            ext = file_name.split('.')[-1].lower()

            try:
                if ext == 'pdf':
                    # Directly insert the existing PDF pages
                    with fitz.open(stream=file_data, filetype="pdf") as sub_doc:
                        main_doc.insert_pdf(sub_doc)

                elif ext in ['jpg', 'jpeg', 'png', 'bmp', 'tiff']:
                    # Convert Image to PDF page
                    img = Image.open(io.BytesIO(file_data))
                    
                    # Fix for high-resolution: Limit max dimension to 2000px 
                    # while keeping aspect ratio, so the PDF isn't massive.
                    if max(img.size) > 2000:
                        img.thumbnail((2000, 2000))
                    
                    img = img.convert("RGB") # Remove transparency (PNG)
                    
                    # Convert to PDF bytes
                    img_byte_arr = io.BytesIO()
                    img.save(img_byte_arr, format='PDF')
                    
                    with fitz.open(stream=img_byte_arr.getvalue(), filetype="pdf") as img_pdf:
                        main_doc.insert_pdf(img_pdf)

            except Exception as e:
                print(f"Error processing {file_name}: {e}")

    # Return the final PDF as a byte stream for Streamlit
    return main_doc.write()
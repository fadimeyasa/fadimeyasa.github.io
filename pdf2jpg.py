import pymupdf
import os

def pdf_to_jpg(pdf_path, output_dir="cikti_jpg", zoom=2.0):
    os.makedirs(output_dir, exist_ok=True)
    
    pdf_adi = os.path.splitext(os.path.basename(pdf_path))[0]
    kaydedilen_dosyalar = []
    
    doc = pymupdf.open(pdf_path)
    mat = pymupdf.Matrix(zoom, zoom)
    
    for i, sayfa in enumerate(doc, start=1):
        pix = sayfa.get_pixmap(matrix=mat)
        dosya_adi = f"{pdf_adi}{i}.jpg"
        dosya_yolu = os.path.join(output_dir, dosya_adi)
        pix.save(dosya_yolu)
        kaydedilen_dosyalar.append(dosya_yolu)
        print(f"Kaydedildi: {dosya_yolu}")
    
    doc.close()
    return kaydedilen_dosyalar

if __name__ == "__main__":
    pdf_yolu = "o.pdf"  # kendi dosya yolunu yaz
    pdf_to_jpg(pdf_yolu)
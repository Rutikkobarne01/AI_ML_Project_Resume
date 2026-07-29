from docx import Document


def extract_doc_text(doc_path):

    text = ""

    try:

        document = Document(doc_path)

        for para in document.paragraphs:
            text += para.text + "\n"

    except Exception as e:
        print("DOCX Error:", e)


    return text
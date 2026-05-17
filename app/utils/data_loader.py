from pypdf import PdfReader


class DataLoader:

    # -----------------------------------
    # LOAD TXT
    # -----------------------------------
    @staticmethod
    def load_txt(file):

        return file.read().decode("utf-8")

    # -----------------------------------
    # LOAD PDF
    # -----------------------------------
    @staticmethod
    def load_pdf(file):

        reader = PdfReader(file)

        text = ""

        for page in reader.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted

        return text

    # -----------------------------------
    # LOAD FILE
    # -----------------------------------
    @staticmethod
    def load_file(uploaded_file):

        if uploaded_file.name.endswith(".txt"):

            return DataLoader.load_txt(
                uploaded_file
            )

        elif uploaded_file.name.endswith(".pdf"):

            return DataLoader.load_pdf(
                uploaded_file
            )

        else:
            raise ValueError(
                "Unsupported file format"
            )
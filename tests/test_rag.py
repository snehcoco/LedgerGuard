from app.rag.text_splitter import split_documents


def test_text_splitter_handles_documents():
    class Document:
        page_content = "A fraud prevention guideline " * 100
        metadata = {}

    chunks = split_documents([Document()])

    assert chunks

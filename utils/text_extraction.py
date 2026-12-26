from newspaper import Article
from pypdf import PdfReader

def extract_from_url(url):
    try:
        a = Article(url)
        a.download(); a.parse()
        return a.title, a.text, a.top_image
    except Exception as e:
        return None, f"URL Error: {e}", None

def extract_from_pdf(f):
    try:
        return "\n".join([p.extract_text() or "" for p in PdfReader(f).pages])
    except Exception as e:
        return f"PDF Error: {e}"

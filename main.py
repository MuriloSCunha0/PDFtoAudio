
import PyPDF2
from tkinter.filedialog import *
from gtts import gTTS
from pydub import AudioSegment
import os
import tempfile
import re

def clean_text(text):
    """Limpa o texto para melhorar a leitura"""
    # Remove quebras de linha desnecessárias
    text = re.sub(r'\n+', ' ', text)
    # Remove espaços extras
    text = re.sub(r'\s+', ' ', text)
    # Remove caracteres especiais problemáticos
    text = re.sub(r'[^\w\s.,!?;:-]', '', text)
    return text.strip()

def pdf_to_audiobook():
    print("Selecione o arquivo PDF...")
    book = askopenfilename(filetypes=[("PDF files", "*.pdf")])
    
    if not book:
        print("Nenhum arquivo selecionado.")
        return
    
    print(f"Processando: {os.path.basename(book)}")
    
    # Lê o PDF
    pdfReader = PyPDF2.PdfReader(book)
    pages = len(pdfReader.pages)
    print(f"Total de páginas: {pages}")
    
    # Extrai todo o texto
    full_text = ""
    for num in range(pages):
        print(f"Processando página {num + 1}/{pages}")
        page = pdfReader.pages[num]
        text = page.extract_text()
        if text.strip():  # Só adiciona se há texto na página
            full_text += clean_text(text) + " "
    
    if not full_text.strip():
        print("Nenhum texto encontrado no PDF.")
        return
    
    print("Texto extraído com sucesso. Gerando áudio...")
    
    # Gera o áudio usando gTTS (qualidade melhor)
    tts = gTTS(text=full_text, lang='pt', slow=False)
    
    # Nome do arquivo de saída
    pdf_name = os.path.splitext(os.path.basename(book))[0]
    output_file = os.path.join(os.path.dirname(book), f"{pdf_name}_audiobook.mp3")
    
    # Salva o áudio
    tts.save(output_file)
    
    print(f"Audiobook salvo como: {output_file}")
    print("Processo concluído!")

if __name__ == "__main__":
    pdf_to_audiobook()

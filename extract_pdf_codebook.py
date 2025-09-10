#!/usr/bin/env python3
"""
Script to extract text from the Afrobarometer PDF codebook.
This script helps convert the PDF to text format for codebook extraction.
"""

import sys
import os
from pathlib import Path

def extract_pdf_with_pypdf2():
    """Extract text using PyPDF2 library."""
    try:
        import PyPDF2
        
        pdf_path = "data/reference/AB_R9.MergeCodebook_25Jun24.final_.pdf"
        
        if not os.path.exists(pdf_path):
            print(f"Error: PDF file not found at {pdf_path}")
            return None
        
        print(f"Extracting text from {pdf_path}...")
        
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            text = ""
            
            print(f"PDF has {len(reader.pages)} pages")
            
            for i, page in enumerate(reader.pages):
                print(f"Processing page {i+1}...")
                page_text = page.extract_text()
                text += page_text + "\n"
        
        # Save extracted text
        output_path = "data/reference/codebook_extracted_text.txt"
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(text)
        
        print(f"Text extracted and saved to {output_path}")
        print(f"Total characters extracted: {len(text)}")
        
        return text
        
    except ImportError:
        print("PyPDF2 not installed. Install with: pip install PyPDF2")
        return None
    except Exception as e:
        print(f"Error extracting PDF: {e}")
        return None


def extract_pdf_with_pdfplumber():
    """Extract text using pdfplumber library (better for complex layouts)."""
    try:
        import pdfplumber
        
        pdf_path = "data/reference/AB_R9.MergeCodebook_25Jun24.final_.pdf"
        
        if not os.path.exists(pdf_path):
            print(f"Error: PDF file not found at {pdf_path}")
            return None
        
        print(f"Extracting text from {pdf_path} using pdfplumber...")
        
        text = ""
        with pdfplumber.open(pdf_path) as pdf:
            print(f"PDF has {len(pdf.pages)} pages")
            
            for i, page in enumerate(pdf.pages):
                print(f"Processing page {i+1}...")
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        
        # Save extracted text
        output_path = "data/reference/codebook_extracted_text.txt"
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(text)
        
        print(f"Text extracted and saved to {output_path}")
        print(f"Total characters extracted: {len(text)}")
        
        return text
        
    except ImportError:
        print("pdfplumber not installed. Install with: pip install pdfplumber")
        return None
    except Exception as e:
        print(f"Error extracting PDF: {e}")
        return None


def main():
    """Main function to extract PDF text."""
    print("Afrobarometer PDF Codebook Text Extractor")
    print("=" * 50)
    
    # Try pdfplumber first (better for complex layouts)
    text = extract_pdf_with_pdfplumber()
    
    # Fallback to PyPDF2 if pdfplumber fails
    if not text:
        print("\nTrying PyPDF2 as fallback...")
        text = extract_pdf_with_pypdf2()
    
    if text:
        print("\n✅ PDF text extraction completed successfully!")
        print("\nNext steps:")
        print("1. Review the extracted text in 'data/reference/codebook_extracted_text.txt'")
        print("2. Copy the relevant sections and paste them into the Streamlit app")
        print("3. Use the 'Extract from PDF' tab in the Codebook section")
        
        # Show a preview of the extracted text
        print("\n📄 Preview of extracted text (first 500 characters):")
        print("-" * 50)
        print(text[:500] + "..." if len(text) > 500 else text)
        print("-" * 50)
    else:
        print("\n❌ Failed to extract text from PDF.")
        print("\nPlease try one of these alternatives:")
        print("1. Install required libraries: pip install pdfplumber PyPDF2")
        print("2. Use an online PDF-to-text converter")
        print("3. Use command line tools like pdftotext")


if __name__ == "__main__":
    main()

"""
TODO: Implement web content extraction using LangChain WebBaseLoader

Requirements:
1. Use WebBaseLoader to extract content from web pages
2. Clean and preprocess the extracted text
3. Implement text chunking with overlap
4. Save processed chunks with metadata
5. Handle edge cases (empty content, large documents)

Example usage:
    python extract_content.py --url https://example.com
"""

# import os
# import argparse
# from dotenv import load_dotenv

# load_dotenv()

# def extract_content_from_url(url: str):
#     """
#     TODO: Implement content extraction from URL
    
#     Args:
#         url (str): Website URL to extract content from
        
#     Returns:
#         list: List of processed text chunks with metadata
#     """
#     pass

# def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 200):
#     """
#     TODO: Implement text chunking with overlap
    
#     Args:
#         text (str): Text to chunk
#         chunk_size (int): Size of each chunk
#         overlap (int): Overlap between chunks
        
#     Returns:
#         list: List of text chunks
#     """
#     pass

# def save_chunks(chunks: list, output_dir: str = "data/extracted_content"):
#     """
#     TODO: Save processed chunks to files
    
#     Args:
#         chunks (list): List of text chunks
#         output_dir (str): Directory to save chunks
#     """
#     pass

# if __name__ == "__main__":
#     parser = argparse.ArgumentParser(description="Extract content from web pages")
#     parser.add_argument("--url", required=True, help="URL to extract content from")
#     parser.add_argument("--output", default="data/extracted_content", help="Output directory")
    
#     args = parser.parse_args()
    
#     # TODO: Implement main execution logic
#     print(f"TODO: Extract content from {args.url}")


"""
Implement web content extraction using LangChain WebBaseLoader

Requirements:
1. Use WebBaseLoader to extract content from web pages
2. Clean and preprocess the extracted text
3. Implement text chunking with overlap
4. Save processed chunks with metadata
5. Handle edge cases (empty content, large documents)

Example usage:
    python extract_content.py --url https://example.com
"""

import os
import json
import argparse
from datetime import datetime
from typing import List, Dict, Any
from dotenv import load_dotenv

# LangChain imports
try:
    from langchain_community.document_loaders import WebBaseLoader
except ImportError:
    from langchain.document_loaders import WebBaseLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from bs4 import BeautifulSoup

load_dotenv()


def extract_content_from_url(url: str) -> Dict[str, Any]:
    """
    Extract and clean content from a URL using WebBaseLoader
    
    Args:
        url (str): Website URL to extract content from
        
    Returns:
        Dict: Contains 'content', 'title', 'source_url', 'extraction_time'
        
    Raises:
        Exception: If content extraction fails
    """
    print(f"Extracting content from: {url}")
    
    try:
        # Load content using WebBaseLoader
        loader = WebBaseLoader(url)
        docs = loader.load()
        
        if not docs or not docs[0].page_content.strip():
            print("⚠️  Warning: No content found at URL")
            return {
                "content": "",
                "title": "No content",
                "source_url": url,
                "extraction_time": datetime.now().isoformat(),
                "success": False
            }
        
        raw_content = docs[0].page_content
        
        # Clean HTML tags and extra whitespace
        soup = BeautifulSoup(raw_content, 'html.parser')
        cleaned_content = soup.get_text()
        
        # Remove excessive whitespace
        cleaned_content = '\n'.join(
            line.strip() for line in cleaned_content.split('\n') if line.strip()
        )
        
        print(f" Successfully extracted {len(cleaned_content)} characters")
        
        return {
            "content": cleaned_content,
            "title": docs[0].metadata.get("title", "Untitled"),
            "source_url": url,
            "extraction_time": datetime.now().isoformat(),
            "success": True,
            "raw_length": len(raw_content),
            "cleaned_length": len(cleaned_content)
        }
        
    except Exception as e:
        print(f" Error extracting content: {str(e)}")
        return {
            "content": "",
            "title": "Error",
            "source_url": url,
            "extraction_time": datetime.now().isoformat(),
            "success": False,
            "error": str(e)
        }


def clean_text(text: str = None) -> str:
    """
    Clean and normalize text by removing extra whitespace and empty strings
    
    Args:
        text (str): Text to clean (can be None or empty)
        
    Returns:
        str: Cleaned text with normalized whitespace
        
    Examples:
        >>> clean_text("  hello   world  ")
        'hello world'
        >>> clean_text("")
        ''
        >>> clean_text(None)
        ''
    """
    if not text:
        return ""
    
    # Remove leading/trailing whitespace and normalize internal whitespace
    cleaned = ' '.join(text.split())
    return cleaned


def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 200) -> List[Dict[str, Any]]:
    """
    Split text into overlapping chunks with metadata
    
    Args:
        text (str): Text to chunk
        chunk_size (int): Size of each chunk in characters
        overlap (int): Overlap between chunks in characters
        
    Returns:
        List[Dict]: List of chunks with metadata (content, index, start_char, end_char)
    """
    if not text or not text.strip():
        print("Warning: Empty text provided")
        return []
    
    print(f"Chunking text with size={chunk_size}, overlap={overlap}")
    
    # Use RecursiveCharacterTextSplitter for better semantic chunking
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=overlap,
        separators=["\n\n", "\n", ". ", " ", ""]
    )
    
    chunks_text = splitter.split_text(text)
    
    # Convert to list with metadata
    chunks = []
    char_position = 0
    
    for idx, chunk_content in enumerate(chunks_text):
        # Find actual position in original text
        start_char = text.find(chunk_content, char_position)
        if start_char == -1:
            start_char = char_position
        
        end_char = start_char + len(chunk_content)
        char_position = end_char - overlap if idx < len(chunks_text) - 1 else end_char
        
        chunks.append({
            "chunk_index": idx,
            "content": chunk_content,
            "length": len(chunk_content),
            "start_char": start_char,
            "end_char": end_char
        })
    
    print(f" Created {len(chunks)} chunks")
    return chunks


def save_chunks(chunks: List[Dict], metadata: Dict, output_dir: str = "data/extracted_content") -> str:
    """
    Save processed chunks to JSON file with metadata
    
    Args:
        chunks (List[Dict]): List of text chunks with metadata
        metadata (Dict): Document metadata (title, source_url, etc.)
        output_dir (str): Directory to save chunks
        
    Returns:
        str: Path to saved file
    """
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Generate filename from URL or timestamp
    if "source_url" in metadata:
        # Extract domain from URL for filename
        domain = metadata["source_url"].split("//")[-1].split("/")[0].replace(".", "_")
        filename = f"{domain}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    else:
        filename = f"content_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    
    filepath = os.path.join(output_dir, filename)
    
    # Prepare data for saving
    output_data = {
        "metadata": metadata,
        "chunks": chunks,
        "total_chunks": len(chunks),
        "saved_at": datetime.now().isoformat()
    }
    
    # Save to JSON
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(output_data, f, indent=2, ensure_ascii=False)
        
        total_chars = sum(chunk["length"] for chunk in chunks)
        print(f"Saved {len(chunks)} chunks ({total_chars} total chars) to: {filepath}")
        return filepath
        
    except Exception as e:
        print(f"Error saving chunks: {str(e)}")
        raise


def main():
    """Main execution logic"""
    parser = argparse.ArgumentParser(description="Extract content from web pages")
    parser.add_argument("--url", required=True, help="URL to extract content from")
    parser.add_argument("--output", default="data/extracted_content", help="Output directory")
    parser.add_argument("--chunk-size", type=int, default=1000, help="Chunk size in characters")
    parser.add_argument("--overlap", type=int, default=200, help="Overlap between chunks")
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("WEB CONTENT EXTRACTION PIPELINE")
    print("=" * 60)
    
    # Step 1: Extract content from URL
    extraction_result = extract_content_from_url(args.url)
    
    if not extraction_result["success"]:
        print("Extraction failed. Exiting.")
        return
    
    # Step 2: Chunk the text
    chunks = chunk_text(
        extraction_result["content"],
        chunk_size=args.chunk_size,
        overlap=args.overlap
    )
    
    if not chunks:
        print("No chunks created. Exiting.")
        return
    
    # Step 3: Save chunks
    saved_path = save_chunks(chunks, extraction_result, args.output)
    
    print("=" * 60)
    print("EXTRACTION COMPLETE")
    print(f"   URL: {args.url}")
    print(f"   Chunks: {len(chunks)}")
    print(f"   Saved to: {saved_path}")
    print("=" * 60)


if __name__ == "__main__":
    main()




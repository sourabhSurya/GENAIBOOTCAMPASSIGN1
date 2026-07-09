# """
# TODO: Implement basic RAG system using vector stores and DIAL API

# Requirements:
# 1. Load processed content from extract_content.py
# 2. Create embeddings and populate vector store
# 3. Implement similarity search for retrieval
# 4. Build prompt template with retrieved context
# 5. Generate responses using EPAM DIAL API

# Example usage:
#     python basic_rag.py --query "What is the main topic of the content?"
# """

# import os
# import argparse
# from dotenv import load_dotenv
# from utils.dial_client import DIALClient

# load_dotenv()

# class BasicRAG:
#     def __init__(self, vector_store_type="faiss"):
#         """
#         TODO: Initialize RAG system
        
#         Args:
#             vector_store_type (str): Type of vector store to use (faiss/chromadb)
#         """
#         self.dial_client = DIALClient()
#         # TODO: Initialize vector store and embeddings
#         pass
    
#     def load_documents(self, content_dir: str = "data/extracted_content"):
#         """
#         TODO: Load processed documents from content directory
        
#         Args:
#             content_dir (str): Directory containing processed content
#         """
#         pass
    
#     def create_vector_store(self, documents: list):
#         """
#         TODO: Create vector store from documents
        
#         Args:
#             documents (list): List of documents to index
#         """
#         pass
    
#     def retrieve_relevant_docs(self, query: str, k: int = 3):
#         """
#         TODO: Retrieve relevant documents for query
        
#         Args:
#             query (str): User query
#             k (int): Number of documents to retrieve
            
#         Returns:
#             list: List of relevant documents
#         """
#         pass
    
#     def generate_response(self, query: str, retrieved_docs: list):
#         """
#         TODO: Generate response using DIAL API and retrieved context
        
#         Args:
#             query (str): User query
#             retrieved_docs (list): Retrieved relevant documents
            
#         Returns:
#             str: Generated response
#         """
#         pass
    
#     def query(self, query: str):
#         """
#         TODO: Complete RAG pipeline - retrieve and generate
        
#         Args:
#             query (str): User query
            
#         Returns:
#             str: Generated response
#         """
#         pass

# if __name__ == "__main__":
    # parser = argparse.ArgumentParser(description="Basic RAG Question Answering")
    # parser.add_argument("--query", required=True, help="Query to ask")
    # parser.add_argument("--vector-store", default="faiss", choices=["faiss", "chromadb"], help="Vector store type")
    
    # args = parser.parse_args()
    
    # # TODO: Implement main execution logic
    # print(f"TODO: Answer query: {args.query}")


"""
Basic RAG (Retrieval-Augmented Generation) system using vector stores and DIAL API

Requirements:
1. Load processed content from extract_content.py
2. Create embeddings and populate vector store
3. Implement similarity search for retrieval
4. Build prompt template with retrieved context
5. Generate responses using EPAM DIAL API

Example usage:
    python basic_rag.py --query "What is the main topic of the content?"
    python basic_rag.py --query "Explain the concept" --vector-store chromadb
"""

import os
import json
import argparse
import glob
from typing import List, Dict, Any, Tuple
from dotenv import load_dotenv
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss
import chromadb
from chromadb.config import Settings
import tempfile
import shutil

from utils.dial_client import DIALClient

load_dotenv()


class BasicRAG:
    def __init__(self, vector_store_type: str = "faiss"):
        """
        Initialize RAG system with chosen vector store backend
        
        Args:
            vector_store_type (str): Type of vector store to use ("faiss" or "chromadb")
        """
        print(f"\n Initializing Basic RAG System")
        print(f"   Vector Store Type: {vector_store_type}")
        
        self.vector_store_type = vector_store_type.lower()
        self.dial_client = DIALClient()
        
        # Initialize embedding model
        print("   Loading embedding model: all-MiniLM-L6-v2...")
        self.embedding_model = SentenceTransformer("all-MiniLM-L6-v2")
        self.embedding_dim = 384
        print("   ✅ Embedding model loaded")
        
        # Initialize containers
        self.documents = []
        self.embeddings = None
        self.vector_store = None
        
        # Setup ChromaDB temporary directory if needed
        if self.vector_store_type == "chromadb":
            self.temp_dir = tempfile.mkdtemp()
            self.chroma_db_path = os.path.join(self.temp_dir, "chroma_db")
            os.makedirs(self.chroma_db_path, exist_ok=True)
            self.chroma_client = None
            self.chroma_collection = None
        
        print("   ✅ RAG System initialized successfully\n")
    
    def load_documents(self, content_dir: str = "data/extracted_content") -> List[Dict[str, Any]]:
        """
        Load processed documents from content directory
        
        Args:
            content_dir (str): Directory containing processed JSON chunks
            
        Returns:
            List[Dict]: List of documents with content and metadata
        """
        print(f"📥 Loading documents from: {content_dir}")
        
        if not os.path.exists(content_dir):
            print(f"❌ Error: Directory '{content_dir}' not found")
            print(f"   Create extracted content using: python extract_content.py --url <URL>")
            return []
        
        documents = []
        json_files = glob.glob(os.path.join(content_dir, "*.json"))
        
        if not json_files:
            print(f"⚠️  Warning: No JSON files found in {content_dir}")
            print(f"   Please run: python extract_content.py --url <URL>")
            return []
        
        print(f"   Found {len(json_files)} files to load...")
        
        for json_file in json_files:
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                # Extract metadata
                metadata = data.get("metadata", {})
                source_url = metadata.get("source_url", "Unknown")
                
                # Extract chunks
                chunks = data.get("chunks", [])
                
                for chunk in chunks:
                    doc = {
                        "content": chunk.get("content", ""),
                        "source_url": source_url,
                        "chunk_index": chunk.get("chunk_index", 0),
                        "original_file": os.path.basename(json_file)
                    }
                    documents.append(doc)
            
            except json.JSONDecodeError:
                print(f"   ⚠️  Warning: Failed to parse {json_file}")
            except Exception as e:
                print(f"   ⚠️  Warning: Error loading {json_file}: {str(e)}")
        
        self.documents = documents
        
        if documents:
            print(f"✅ Loaded {len(documents)} document chunks")
            return documents
        else:
            print(f"❌ No documents loaded. Please check your data directory.")
            return []
    
    def create_vector_store(self, documents: List[Dict[str, Any]] = None):
        """
        Create vector store from documents
        
        Args:
            documents (List[Dict]): List of documents to index. If None, uses self.documents
        """
        if documents is None:
            documents = self.documents
        
        if not documents:
            print("❌ Error: No documents provided for vector store creation")
            return False
        
        print(f"\n🔨 Creating vector store ({self.vector_store_type})...")
        print(f"   Indexing {len(documents)} documents")
        
        try:
            # Extract content from documents
            contents = [doc["content"] for doc in documents]
            
            # Generate embeddings
            print("   🔢 Generating embeddings...")
            embeddings = self.embedding_model.encode(
                contents,
                convert_to_numpy=True,
                show_progress_bar=True
            )
            self.embeddings = embeddings
            
            print(f"   ✅ Generated {len(embeddings)} embeddings ({embeddings.shape[1]}D)")
            
            if self.vector_store_type == "faiss":
                self._create_faiss_store(embeddings)
            elif self.vector_store_type == "chromadb":
                self._create_chromadb_store(embeddings)
            else:
                print(f" Error: Unknown vector store type '{self.vector_store_type}'")
                return False
            
            print("✅ Vector store created successfully\n")
            return True
        
        except Exception as e:
            print(f" Error creating vector store: {str(e)}")
            return False
    
    def _create_faiss_store(self, embeddings: np.ndarray):
        """
        Create FAISS vector store
        
        Args:
            embeddings (np.ndarray): Embedding vectors
        """
        print("   Creating FAISS index...")
        
        # Convert to float32 (required by FAISS)
        embeddings_float32 = embeddings.astype('float32')
        
        # Create FAISS index
        index = faiss.IndexFlatL2(self.embedding_dim)
        index.add(embeddings_float32)
        
        self.vector_store = index
        print(f"   ✅ FAISS index created: {index.ntotal} vectors indexed")
    
    def _create_chromadb_store(self, embeddings: np.ndarray):
        """
        Create ChromaDB vector store
        
        Args:
            embeddings (np.ndarray): Embedding vectors
        """
        print("   Creating ChromaDB collection...")
        
        # Initialize ChromaDB client
        settings = Settings(
            chroma_db_impl="duckdb+parquet",
            persist_directory=self.chroma_db_path,
            anonymized_telemetry=False
        )
        self.chroma_client = chromadb.Client(settings)
        
        # Create collection
        self.chroma_collection = self.chroma_client.create_collection(
            name="rag_documents",
            metadata={"hnsw:space": "cosine"}
        )
        
        # Prepare data
        ids = [str(i) for i in range(len(self.documents))]
        embeddings_list = embeddings.tolist()
        contents = [doc["content"] for doc in self.documents]
        
        # Create metadata list
        metadatas = []
        for doc in self.documents:
            metadatas.append({
                "source_url": doc.get("source_url", "Unknown"),
                "chunk_index": str(doc.get("chunk_index", 0))
            })
        
        # Add to collection
        self.chroma_collection.add(
            ids=ids,
            embeddings=embeddings_list,
            documents=contents,
            metadatas=metadatas
        )
        
        self.vector_store = {
            "collection": self.chroma_collection,
            "documents": self.documents
        }
        
        print(f"   ✅ ChromaDB collection created: {len(self.documents)} documents added")
    
    def retrieve_relevant_docs(self, query: str, k: int = 3) -> List[Dict[str, Any]]:
        """
        Retrieve relevant documents for query using similarity search
        
        Args:
            query (str): User query
            k (int): Number of documents to retrieve
            
        Returns:
            List[Dict]: Retrieved relevant documents with scores
        """
        if self.vector_store is None:
            print("❌ Error: Vector store not created. Please call create_vector_store() first.")
            return []
        
        if not query.strip():
            print("❌ Error: Query cannot be empty")
            return []
        
        print(f"\n🔍 Retrieving top {k} documents for query...")
        print(f"   Query: '{query}'")
        
        try:
            # Convert query to embedding
            query_embedding = self.embedding_model.encode(
                query,
                convert_to_numpy=True
            )
            
            retrieved_docs = []
            
            if self.vector_store_type == "faiss":
                retrieved_docs = self._retrieve_faiss(query_embedding, k)
            elif self.vector_store_type == "chromadb":
                retrieved_docs = self._retrieve_chromadb(query_embedding, k)
            
            print(f"✅ Retrieved {len(retrieved_docs)} documents\n")
            return retrieved_docs
        
        except Exception as e:
            print(f"❌ Error retrieving documents: {str(e)}")
            return []
    
    def _retrieve_faiss(self, query_embedding: np.ndarray, k: int) -> List[Dict[str, Any]]:
        """
        Retrieve documents using FAISS
        
        Args:
            query_embedding (np.ndarray): Query embedding
            k (int): Number of documents to retrieve
            
        Returns:
            List[Dict]: Retrieved documents
        """
        # Convert to float32
        query_float32 = query_embedding.astype('float32').reshape(1, -1)
        
        # Search
        distances, indices = self.vector_store.search(query_float32, k=min(k, len(self.documents)))
        
        retrieved_docs = []
        for idx, distance in zip(indices[0], distances[0]):
            # Convert L2 distance to similarity score (0-1)
            similarity = 1 / (1 + distance)
            
            doc = self.documents[idx].copy()
            doc["similarity_score"] = float(similarity)
            retrieved_docs.append(doc)
            
            print(f"   📄 {doc['original_file']} (chunk {doc['chunk_index']}) - Score: {similarity:.4f}")
        
        return retrieved_docs
    
    def _retrieve_chromadb(self, query_embedding: np.ndarray, k: int) -> List[Dict[str, Any]]:
        """
        Retrieve documents using ChromaDB
        
        Args:
            query_embedding (np.ndarray): Query embedding
            k (int): Number of documents to retrieve
            
        Returns:
            List[Dict]: Retrieved documents
        """
        query_list = query_embedding.tolist()
        
        # Query collection
        results = self.chroma_collection.query(
            query_embeddings=[query_list],
            n_results=min(k, len(self.documents))
        )
        
        retrieved_docs = []
        if results["ids"]:
            for idx, distance in zip(results["ids"][0], results["distances"][0]):
                doc_idx = int(idx)
                similarity = 1 - distance  # ChromaDB returns distance, convert to similarity
                
                doc = self.documents[doc_idx].copy()
                doc["similarity_score"] = float(similarity)
                retrieved_docs.append(doc)
                
                print(f"   📄 {doc['original_file']} (chunk {doc['chunk_index']}) - Score: {similarity:.4f}")
        
        return retrieved_docs
    
    def generate_response(self, query: str, retrieved_docs: List[Dict[str, Any]]) -> str:
        """
        Generate response using DIAL API with retrieved context
        
        Args:
            query (str): User query
            retrieved_docs (List[Dict]): Retrieved relevant documents
            
        Returns:
            str: Generated response from DIAL API
        """
        print("\n💭 Generating response using DIAL API...")
        
        if not retrieved_docs:
            print("⚠️  Warning: No documents retrieved for context")
            context = "No relevant documents found."
        else:
            # Combine retrieved documents into context
            context_parts = []
            for i, doc in enumerate(retrieved_docs, 1):
                context_parts.append(
                    f"Document {i} (from {doc['source_url']}):\n{doc['content']}"
                )
            context = "\n\n".join(context_parts)
        
        # Create system prompt for RAG
        system_prompt = """You are a helpful assistant that answers questions based on provided context.

Instructions:
1. ALWAYS answer based ONLY on the provided context
2. If the answer is in the context, provide it with confidence
3. ALWAYS cite which document the answer comes from
4. If the answer is NOT in the provided context, clearly state "Based on the provided context, I don't have information about this."
5. Be concise, accurate, and helpful
6. Structure your answer clearly with complete sentences

Remember: Only use information from the provided context. Do not use external knowledge."""
        
        # Create context message
        context_message = f"""Here is the context for answering the question:

{context}"""
        
        # Prepare messages for DIAL API
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": context_message},
            {"role": "user", "content": f"Question: {query}"}
        ]
        
        try:
            # Call DIAL API
            response = self.dial_client.get_completion(messages)
            
            if response and not response.startswith("❌"):
                print("✅ Response generated successfully\n")
                return response
            else:
                print(f"❌ Error from DIAL API: {response}")
                return f"Error generating response: {response}"
        
        except Exception as e:
            print(f"❌ Error calling DIAL API: {str(e)}")
            return f"Error generating response: {str(e)}"
    
    def query(self, query: str, k: int = 3) -> str:
        """
        Complete RAG pipeline: retrieve relevant documents and generate response
        
        Args:
            query (str): User query
            k (int): Number of documents to retrieve
            
        Returns:
            str: Generated response
        """
        print("\n" + "=" * 70)
        print("🔄 BASIC RAG PIPELINE")
        print("=" * 70)
        
        # Step 1: Retrieve relevant documents
        retrieved_docs = self.retrieve_relevant_docs(query, k=k)
        
        if not retrieved_docs:
            print("⚠️  Warning: No documents retrieved for this query")
            # Try to generate response with no context
            return self.generate_response(query, [])
        
        # Step 2: Generate response with retrieved context
        response = self.generate_response(query, retrieved_docs)
        
        return response


def main():
    """Main execution logic"""
    parser = argparse.ArgumentParser(
        description="Basic RAG Question Answering System",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python basic_rag.py --query "What is machine learning?"
  python basic_rag.py --query "Explain RAG" --vector-store chromadb
  python basic_rag.py --query "Tell me about neural networks" --vector-store faiss
        """
    )
    
    parser.add_argument(
        "--query",
        required=True,
        type=str,
        help="Query to ask the RAG system"
    )
    parser.add_argument(
        "--vector-store",
        default="faiss",
        choices=["faiss", "chromadb"],
        help="Vector store type to use (default: faiss)"
    )
    parser.add_argument(
        "--content-dir",
        default="data/extracted_content",
        help="Directory containing extracted content (default: data/extracted_content)"
    )
    parser.add_argument(
        "--top-k",
        type=int,
        default=3,
        help="Number of documents to retrieve (default: 3)"
    )
    
    args = parser.parse_args()
    
    print("\n" + "=" * 70)
    print("🎯 BASIC RAG - RETRIEVAL AUGMENTED GENERATION")
    print("=" * 70)
    
    try:
        # Initialize RAG system
        rag = BasicRAG(vector_store_type=args.vector_store)
        
        # Load documents
        documents = rag.load_documents(args.content_dir)
        
        if not documents:
            print("\n❌ No documents loaded. Please:")
            print("   1. Run: python extract_content.py --url <YOUR_URL>")
            print("   2. Then run this script again")
            return
        
        # Create vector store
        success = rag.create_vector_store(documents)
        
        if not success:
            print("\n❌ Failed to create vector store")
            return
        
        # Execute query
        print("=" * 70)
        print("📝 PROCESSING QUERY")
        print("=" * 70)
        
        response = rag.query(args.query, k=args.top_k)
        
        # Display final response
        print("\n" + "=" * 70)
        print("📋 ANSWER")
        print("=" * 70)
        print(f"\nQuery: {args.query}\n")
        print(response)
        print("\n" + "=" * 70 + "\n")
    
    except KeyboardInterrupt:
        print("\n\n⚠️  Operation cancelled by user")
    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()


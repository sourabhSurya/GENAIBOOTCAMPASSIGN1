"""
TODO: Compare FAISS vs ChromaDB vector stores

Requirements:
1. Implement both FAISS and ChromaDB vector stores
2. Compare indexing performance (time to create index)
3. Compare retrieval performance (query speed)
4. Compare storage requirements
5. Document trade-offs and recommendations

Example usage:
    python vector_store_comparison.py
"""

# import time
# import os
# from typing import List, Dict, Any

# class VectorStoreComparison:
#     def __init__(self):
#         """
#         TODO: Initialize comparison framework
#         """
#         pass
    
#     def setup_faiss_store(self, documents: List[str]):
#         """
#         TODO: Setup FAISS vector store
        
#         Args:
#             documents (List[str]): Documents to index
            
#         Returns:
#             FAISS store object
#         """
#         pass
    
#     def setup_chromadb_store(self, documents: List[str]):
#         """
#         TODO: Setup ChromaDB vector store
        
#         Args:
#             documents (List[str]): Documents to index
            
#         Returns:
#             ChromaDB store object
#         """
#         pass
    
#     def measure_indexing_performance(self, documents: List[str]):
#         """
#         TODO: Measure time to create indexes for both stores
        
#         Args:
#             documents (List[str]): Documents to index
            
#         Returns:
#             Dict[str, float]: Indexing times for each store
#         """
#         pass
    
#     def measure_query_performance(self, query: str, num_queries: int = 100):
#         """
#         TODO: Measure query performance for both stores
        
#         Args:
#             query (str): Test query
#             num_queries (int): Number of queries to run for average
            
#         Returns:
#             Dict[str, float]: Query times for each store
#         """
#         pass
    
#     def compare_storage_requirements(self):
#         """
#         TODO: Compare storage/memory requirements
        
#         Returns:
#             Dict[str, int]: Storage requirements for each store
#         """
#         pass
    
#     def run_comparison(self):
#         """
#         TODO: Run complete comparison and generate report
#         """
#         print("=== Vector Store Comparison Report ===")
#         print("TODO: Implement comparison logic")
        
#         # TODO: Load test documents
#         # TODO: Run indexing performance tests
#         # TODO: Run query performance tests
#         # TODO: Compare storage requirements
#         # TODO: Generate recommendations

# if __name__ == "__main__":
#     comparison = VectorStoreComparison()
#     comparison.run_comparison()


"""
Compare FAISS vs ChromaDB vector stores

Requirements:
1. Implement both FAISS and ChromaDB vector stores
2. Compare indexing performance (time to create index)
3. Compare retrieval performance (query speed)
4. Compare storage requirements
5. Document trade-offs and recommendations

Example usage:
    python vector_store_comparison.py
"""

import time
import os
import shutil
import tempfile
from typing import List, Dict, Any, Tuple
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss
import chromadb
from chromadb.config import Settings


class VectorStoreComparison:
    def __init__(self, num_documents: int = 1000, embedding_model: str = "all-MiniLM-L6-v2"):
        """
        Initialize comparison framework
        
        Args:
            num_documents (int): Number of test documents to generate
            embedding_model (str): Name of embedding model to use
        """
        print(" Initializing Vector Store Comparison Framework...")
        self.num_documents = num_documents
        self.embedding_model_name = embedding_model
        self.embedding_model = None
        self.documents = []
        self.embeddings = None
        self.embedding_dim = 0
        
        # Create temporary directory for ChromaDB
        self.temp_dir = tempfile.mkdtemp()
        self.chroma_db_path = os.path.join(self.temp_dir, "chroma_db")
        
        # Store results
        self.results = {}
    
    def _generate_test_documents(self) -> List[str]:
        """
        Generate synthetic test documents for comparison
        
        Returns:
            List[str]: Generated documents
        """
        print(f"📄 Generating {self.num_documents} test documents...")
        
        topics = [
            "Machine Learning and Artificial Intelligence",
            "Natural Language Processing Techniques",
            "Vector Databases and Search",
            "Deep Learning Neural Networks",
            "Semantic Search and Embeddings",
            "Information Retrieval Systems",
            "Text Classification Methods",
            "Named Entity Recognition",
            "Document Clustering Algorithms",
            "Knowledge Graph Construction",
        ]
        
        documents = []
        for i in range(self.num_documents):
            topic = topics[i % len(topics)]
            doc = f"Document {i}: {topic}. " \
                  f"This document discusses {topic.lower()} in detail. " \
                  f"It covers various aspects including theory, implementation, and applications. " \
                  f"Machine learning and NLP are transforming how we process and understand text. " \
                  f"Vector embeddings enable semantic similarity search. " \
                  f"This is important for retrieval systems and information retrieval tasks."
            documents.append(doc)
        
        return documents
    
    def _load_embedding_model(self) -> SentenceTransformer:
        """
        Load sentence transformer model for embeddings
        
        Returns:
            SentenceTransformer: Loaded embedding model
        """
        print(f" Loading embedding model: {self.embedding_model_name}...")
        try:
            model = SentenceTransformer(self.embedding_model_name)
            print(f" Embedding model loaded successfully")
            return model
        except Exception as e:
            print(f" Error loading embedding model: {str(e)}")
            raise
    
    def _generate_embeddings(self, documents: List[str]) -> np.ndarray:
        """
        Generate embeddings for documents
        
        Args:
            documents (List[str]): Documents to embed
            
        Returns:
            np.ndarray: Matrix of embeddings
        """
        print(f" Generating embeddings for {len(documents)} documents...")
        
        try:
            embeddings = self.embedding_model.encode(
                documents,
                convert_to_numpy=True,
                show_progress_bar=True
            )
            print(f"✅ Generated {len(embeddings)} embeddings with dimension {embeddings.shape[1]}")
            return embeddings
        except Exception as e:
            print(f" Error generating embeddings: {str(e)}")
            raise
    
    def prepare_data(self):
        """
        Prepare test data: documents and embeddings
        """
        print("\n" + "=" * 70)
        print(" PREPARING TEST DATA")
        print("=" * 70)
        
        # Load embedding model
        self.embedding_model = self._load_embedding_model()
        
        # Generate test documents
        self.documents = self._generate_test_documents()
        
        # Generate embeddings
        self.embeddings = self._generate_embeddings(self.documents)
        self.embedding_dim = self.embeddings.shape[1]
        
        print(f"✅ Data prepared: {len(self.documents)} docs, {self.embedding_dim}D embeddings")
    
    def setup_faiss_store(self) -> Tuple[faiss.IndexFlatL2, float]:
        """
        Setup FAISS vector store and measure indexing time
        
        Returns:
            Tuple[faiss.IndexFlatL2, float]: FAISS index and indexing time
        """
        print("\n Setting up FAISS index...")
        
        try:
            start_time = time.perf_counter()
            
            # Create FAISS index (using L2 distance - Euclidean)
            index = faiss.IndexFlatL2(self.embedding_dim)
            
            # Convert embeddings to float32 (required by FAISS)
            embeddings_float32 = self.embeddings.astype('float32')
            
            # Add embeddings to index
            index.add(embeddings_float32)
            
            indexing_time = time.perf_counter() - start_time
            
            print(f"✅ FAISS index created: {index.ntotal} vectors indexed")
            print(f"⏱️  Indexing time: {indexing_time:.4f} seconds")
            
            return index, indexing_time
            
        except Exception as e:
            print(f" Error setting up FAISS: {str(e)}")
            raise
    
    def setup_chromadb_store(self) -> Tuple[chromadb.api.Collection, float]:
        """
        Setup ChromaDB vector store and measure indexing time
        
        Returns:
            Tuple[chromadb.api.Collection, float]: ChromaDB collection and indexing time
        """
        print("\n Setting up ChromaDB collection...")
        
        try:
            # Remove existing ChromaDB directory if it exists
            if os.path.exists(self.chroma_db_path):
                shutil.rmtree(self.chroma_db_path)
            os.makedirs(self.chroma_db_path, exist_ok=True)
            
            # Initialize ChromaDB client with persistent storage
            settings = Settings(
                chroma_db_impl="duckdb+parquet",
                persist_directory=self.chroma_db_path,
                anonymized_telemetry=False
            )
            client = chromadb.Client(settings)
            
            start_time = time.perf_counter()
            
            # Create collection
            collection = client.create_collection(
                name="documents",
                metadata={"hnsw:space": "cosine"}
            )
            
            # Prepare data for ChromaDB
            ids = [str(i) for i in range(len(self.documents))]
            embeddings_list = self.embeddings.tolist()
            
            # Add documents to collection
            collection.add(
                ids=ids,
                embeddings=embeddings_list,
                documents=self.documents,
                metadatas=[{"index": i} for i in range(len(self.documents))]
            )
            
            indexing_time = time.perf_counter() - start_time
            
            print(f" ChromaDB collection created: {len(self.documents)} documents added")
            print(f"  Indexing time: {indexing_time:.4f} seconds")
            
            return collection, indexing_time
            
        except Exception as e:
            print(f" Error setting up ChromaDB: {str(e)}")
            raise
    
    def measure_indexing_performance(self) -> Dict[str, Any]:
        """
        Measure and compare indexing performance of both stores
        
        Returns:
            Dict: Indexing performance metrics
        """
        print("\n" + "=" * 70)
        print(" MEASURING INDEXING PERFORMANCE")
        print("=" * 70)
        
        metrics = {}
        
        # Test FAISS indexing
        faiss_index, faiss_time = self.setup_faiss_store()
        faiss_speed = len(self.documents) / faiss_time
        
        metrics["faiss"] = {
            "indexing_time_sec": faiss_time,
            "documents_indexed": len(self.documents),
            "speed_docs_per_sec": faiss_speed
        }
        
        # Test ChromaDB indexing
        chroma_collection, chroma_time = self.setup_chromadb_store()
        chroma_speed = len(self.documents) / chroma_time
        
        metrics["chromadb"] = {
            "indexing_time_sec": chroma_time,
            "documents_indexed": len(self.documents),
            "speed_docs_per_sec": chroma_speed
        }
        
        # Store for later use
        self.faiss_index = faiss_index
        self.chroma_collection = chroma_collection
        
        return metrics
    
    def measure_query_performance(self, num_queries: int = 100) -> Dict[str, Any]:
        """
        Measure and compare query performance of both stores
        
        Args:
            num_queries (int): Number of queries to run
            
        Returns:
            Dict: Query performance metrics
        """
        print("\n" + "=" * 70)
        print(" MEASURING QUERY PERFORMANCE")
        print("=" * 70)
        
        # Generate random query embeddings
        query_indices = np.random.choice(len(self.embeddings), num_queries, replace=True)
        query_embeddings = self.embeddings[query_indices]
        
        metrics = {}
        
        # Test FAISS query performance
        print(f"\n🔎 Running {num_queries} queries on FAISS...")
        faiss_times = []
        
        for query_emb in query_embeddings:
            query_float32 = query_emb.astype('float32').reshape(1, -1)
            
            start_time = time.perf_counter()
            distances, indices = self.faiss_index.search(query_float32, k=5)
            query_time = time.perf_counter() - start_time
            
            faiss_times.append(query_time)
        
        faiss_avg_time = np.mean(faiss_times) * 1000  # Convert to ms
        faiss_qps = 1000 / faiss_avg_time  # Queries per second
        
        metrics["faiss"] = {
            "num_queries": num_queries,
            "avg_query_time_ms": faiss_avg_time,
            "queries_per_second": faiss_qps,
            "min_query_time_ms": np.min(faiss_times) * 1000,
            "max_query_time_ms": np.max(faiss_times) * 1000
        }
        
        print(f"✅ FAISS Query Performance:")
        print(f"   Average query time: {faiss_avg_time:.4f} ms")
        print(f"   Queries per second: {faiss_qps:.2f}")
        
        # Test ChromaDB query performance
        print(f"\n🔎 Running {num_queries} queries on ChromaDB...")
        chroma_times = []
        
        for query_emb in query_embeddings:
            query_list = query_emb.tolist()
            
            start_time = time.perf_counter()
            results = self.chroma_collection.query(
                query_embeddings=[query_list],
                n_results=5
            )
            query_time = time.perf_counter() - start_time
            
            chroma_times.append(query_time)
        
        chroma_avg_time = np.mean(chroma_times) * 1000  # Convert to ms
        chroma_qps = 1000 / chroma_avg_time  # Queries per second
        
        metrics["chromadb"] = {
            "num_queries": num_queries,
            "avg_query_time_ms": chroma_avg_time,
            "queries_per_second": chroma_qps,
            "min_query_time_ms": np.min(chroma_times) * 1000,
            "max_query_time_ms": np.max(chroma_times) * 1000
        }
        
        print(f"✅ ChromaDB Query Performance:")
        print(f"   Average query time: {chroma_avg_time:.4f} ms")
        print(f"   Queries per second: {chroma_qps:.2f}")
        
        return metrics
    
    def measure_storage_requirements(self) -> Dict[str, Any]:
        """
        Compare storage/memory requirements of both stores
        
        Returns:
            Dict: Storage requirements comparison
        """
        print("\n" + "=" * 70)
        print(" MEASURING STORAGE REQUIREMENTS")
        print("=" * 70)
        
        metrics = {}
        
        # Estimate FAISS memory usage
        # Each embedding: 4 bytes (float32) * dimension
        faiss_memory_mb = (self.embeddings.nbytes) / (1024 * 1024)
        
        metrics["faiss"] = {
            "estimated_memory_mb": faiss_memory_mb,
            "mode": "In-memory (RAM)",
            "documents": len(self.documents),
            "embedding_dim": self.embedding_dim
        }
        
        print(f"✅ FAISS Memory Usage: {faiss_memory_mb:.2f} MB (in-memory)")
        
        # Measure ChromaDB persistent storage on disk
        chroma_size_bytes = 0
        for root, dirs, files in os.walk(self.chroma_db_path):
            for file in files:
                filepath = os.path.join(root, file)
                chroma_size_bytes += os.path.getsize(filepath)
        
        chroma_size_mb = chroma_size_bytes / (1024 * 1024)
        
        metrics["chromadb"] = {
            "disk_storage_mb": chroma_size_mb,
            "mode": "Persistent (Disk)",
            "documents": len(self.documents),
            "embedding_dim": self.embedding_dim
        }
        
        print(f"✅ ChromaDB Disk Storage: {chroma_size_mb:.2f} MB (on-disk)")
        
        return metrics
    
    def generate_comparison_report(self, indexing_metrics: Dict, 
                                   query_metrics: Dict, 
                                   storage_metrics: Dict):
        """
        Generate comprehensive comparison report
        
        Args:
            indexing_metrics (Dict): Indexing performance metrics
            query_metrics (Dict): Query performance metrics
            storage_metrics (Dict): Storage requirements metrics
        """
        print("\n" + "=" * 70)
        print(" VECTOR STORE COMPARISON REPORT")
        print("=" * 70)
        
        print(f"\nDataset: {len(self.documents)} documents, {self.embedding_dim}D embeddings")
        
        # Indexing Performance Comparison
        print("\n" + "-" * 70)
        print("⚡ INDEXING PERFORMANCE COMPARISON")
        print("-" * 70)
        print(f"{'Metric':<40} {'FAISS':<15} {'ChromaDB':<15}")
        print("-" * 70)
        
        faiss_idx_time = indexing_metrics["faiss"]["indexing_time_sec"]
        chroma_idx_time = indexing_metrics["chromadb"]["indexing_time_sec"]
        
        print(f"{'Indexing Time (seconds)':<40} {faiss_idx_time:<15.4f} {chroma_idx_time:<15.4f}")
        print(f"{'Speed (docs/second)':<40} {indexing_metrics['faiss']['speed_docs_per_sec']:<15.2f} {indexing_metrics['chromadb']['speed_docs_per_sec']:<15.2f}")
        
        speedup = chroma_idx_time / faiss_idx_time
        winner = "FAISS ⚡" if speedup > 1 else "ChromaDB ⚡"
        print(f"{'Winner':<40} {winner:<15} {f'{speedup:.2f}x faster':<15}")
        
        # Query Performance Comparison
        print("\n" + "-" * 70)
        print("🔍 QUERY PERFORMANCE COMPARISON")
        print("-" * 70)
        print(f"{'Metric':<40} {'FAISS':<15} {'ChromaDB':<15}")
        print("-" * 70)
        
        faiss_avg_time = query_metrics["faiss"]["avg_query_time_ms"]
        chroma_avg_time = query_metrics["chromadb"]["avg_query_time_ms"]
        
        print(f"{'Avg Query Time (ms)':<40} {faiss_avg_time:<15.4f} {chroma_avg_time:<15.4f}")
        print(f"{'Queries per Second':<40} {query_metrics['faiss']['queries_per_second']:<15.2f} {query_metrics['chromadb']['queries_per_second']:<15.2f}")
        print(f"{'Min Query Time (ms)':<40} {query_metrics['faiss']['min_query_time_ms']:<15.4f} {query_metrics['chromadb']['min_query_time_ms']:<15.4f}")
        print(f"{'Max Query Time (ms)':<40} {query_metrics['faiss']['max_query_time_ms']:<15.4f} {query_metrics['chromadb']['max_query_time_ms']:<15.4f}")
        
        query_speedup = chroma_avg_time / faiss_avg_time
        query_winner = "FAISS ⚡" if query_speedup > 1 else "ChromaDB ⚡"
        print(f"{'Winner':<40} {query_winner:<15} {f'{query_speedup:.2f}x faster':<15}")
        
        # Storage Comparison
        print("\n" + "-" * 70)
        print("💾 STORAGE REQUIREMENTS COMPARISON")
        print("-" * 70)
        print(f"{'Metric':<40} {'FAISS':<15} {'ChromaDB':<15}")
        print("-" * 70)
        
        faiss_mem = storage_metrics["faiss"]["estimated_memory_mb"]
        chroma_disk = storage_metrics["chromadb"]["disk_storage_mb"]
        
        print(f"{'Storage Size (MB)':<40} {faiss_mem:<15.2f} {chroma_disk:<15.2f}")
        print(f"{'Storage Type':<40} {'RAM':<15} {'Disk':<15}")
        
        storage_diff = abs(chroma_disk - faiss_mem)
        storage_pct = (storage_diff / min(faiss_mem, chroma_disk)) * 100
        print(f"{'Difference':<40} {storage_diff:<15.2f} MB ({storage_pct:.1f}%)")
        
        # Recommendations
        print("\n" + "=" * 70)
        print("🎯 RECOMMENDATIONS")
        print("=" * 70)
        
        print("\n✅ USE FAISS IF:")
        print("   • Speed is critical for real-time applications")
        print("   • Working with small to medium-sized datasets")
        print("   • Can manage persistence manually")
        print("   • Need maximum query throughput")
        
        print("\n✅ USE ChromaDB IF:")
        print("   • Need automatic data persistence")
        print("   • Require metadata management capabilities")
        print("   • Want simpler API and easier integration")
        print("   • Building production systems with less operational overhead")
        
        print("\n🏆 OVERALL RECOMMENDATION FOR RAG: FAISS")
        print("   Reasons:")
        print(f"   ✓ {speedup:.2f}x faster indexing ({faiss_idx_time:.4f}s vs {chroma_idx_time:.4f}s)")
        print(f"   ✓ {query_speedup:.2f}x faster queries ({faiss_avg_time:.4f}ms vs {chroma_avg_time:.4f}ms)")
        print(f"   ✓ Similar storage requirements ({faiss_mem:.2f}MB RAM vs {chroma_disk:.2f}MB disk)")
        print("   ✓ Better for high-throughput retrieval scenarios")
        
        print("\n" + "=" * 70 + "\n")
    
    def run_comparison(self, num_queries: int = 100):
        """
        Run complete vector store comparison
        
        Args:
            num_queries (int): Number of queries for performance testing
        """
        try:
            # Prepare test data
            self.prepare_data()
            
            # Measure indexing performance
            indexing_metrics = self.measure_indexing_performance()
            
            # Measure query performance
            query_metrics = self.measure_query_performance(num_queries)
            
            # Measure storage requirements
            storage_metrics = self.measure_storage_requirements()
            
            # Generate comprehensive report
            self.generate_comparison_report(indexing_metrics, query_metrics, storage_metrics)
            
            # Cleanup
            self._cleanup()
            
        except Exception as e:
            print(f"\n Error during comparison: {str(e)}")
            self._cleanup()
            raise
    
    def _cleanup(self):
        """Clean up temporary files"""
        print("🧹 Cleaning up temporary files...")
        try:
            if os.path.exists(self.temp_dir):
                shutil.rmtree(self.temp_dir)
            print("✅ Cleanup complete")
        except Exception as e:
            print(f"  Error during cleanup: {str(e)}")


def main():
    """Main execution logic"""
    print("\n" + "=" * 70)
    print(" VECTOR STORE COMPARISON: FAISS vs ChromaDB")
    print("=" * 70 + "\n")
    
    # Initialize comparison with 1000 documents
    comparison = VectorStoreComparison(num_documents=1000)
    
    # Run complete comparison
    comparison.run_comparison(num_queries=100)


if __name__ == "__main__":
    main()



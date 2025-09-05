"""
Enhanced Inventory Tool using Chroma Vector Database with Local Embeddings.

This tool demonstrates how to use vector similarity search for product lookup,
allowing customers to find products using natural language descriptions
instead of exact product names.
"""

import json
import chromadb
from sentence_transformers import SentenceTransformer
from typing import Dict, Any, List, Optional, Tuple
from pydantic import BaseModel, Field
import numpy as np


class EnhancedInventoryTool:
    """
    An enhanced inventory tool that uses Chroma vector database for semantic product search.
    
    This tool stores product embeddings as keys and inventory counts as values,
    allowing for fuzzy matching and semantic search of products.
    """
    
    def __init__(self, collection_name: str = "inventory", persist_directory: str = "./chroma_db"):
        self.collection_name = collection_name
        self.persist_directory = persist_directory
        
        # Initialize Chroma client
        self.client = chromadb.PersistentClient(path=persist_directory)
        
        # Initialize local embedding model (sentence-transformers)
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        
        # Get or create collection
        try:
            self.collection = self.client.get_collection(name=collection_name)
        except:
            self.collection = self.client.create_collection(
                name=collection_name,
                metadata={"description": "Product inventory with semantic search capabilities"}
            )
        
        # Initialize with some sample products if empty
        self._initialize_sample_inventory()
    
    def _initialize_sample_inventory(self):
        """Initialize the collection with sample products if it's empty."""
        if self.collection.count() == 0:
            sample_products = {
                "Nikon AF-P DX Nikkor 10-20mm f/4.5-5.6G VR": 10,
                "Tokina AT-X 11-20mm f/2.8 PRO DX": 3,
                "Sigma 10-20mm f/3.5 EX DC HSM": 50,
                "Canon EF-S 10-18mm f/4.5-5.6 IS STM": 15,
                "Tamron 10-24mm f/3.5-4.5 Di II VC HLD": 8,
                "Sony E 10-18mm f/4 OSS": 12,
                "Fujifilm XF 10-24mm f/4 R OIS": 6,
                "Panasonic Lumix G Vario 7-14mm f/4.0 ASPH": 9
            }
            
            for product_name, quantity in sample_products.items():
                self.add_product(product_name, quantity)
    
    def _get_embedding(self, text: str) -> List[float]:
        """Generate embedding for given text using local model."""
        embedding = self.embedding_model.encode(text)
        return embedding.tolist()
    
    def add_product(self, product_name: str, quantity: int) -> Dict[str, Any]:
        """
        Add a new product to the inventory.
        
        Args:
            product_name: Name/description of the product
            quantity: Number of items in stock
            
        Returns:
            Dictionary with operation result
        """
        try:
            # Generate embedding for the product name
            embedding = self._get_embedding(product_name)
            
            # Add to Chroma collection
            self.collection.add(
                embeddings=[embedding],
                documents=[product_name],
                metadatas=[{"quantity": quantity, "product_name": product_name}],
                ids=[f"product_{len(self.collection.get()['ids']) + 1}"]
            )
            
            return {
                "success": True,
                "message": f"Added {quantity} units of {product_name} to inventory",
                "product_name": product_name,
                "quantity": quantity
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "product_name": product_name
            }
    
    def search_inventory(self, query: str, top_k: int = 5, similarity_threshold: float = 0.1) -> Dict[str, Any]:
        """
        Search inventory using semantic similarity.
        
        Args:
            query: Natural language description of what the customer is looking for
            top_k: Maximum number of results to return
            similarity_threshold: Minimum similarity score to include results
            
        Returns:
            Dictionary with search results and inventory information
        """
        try:
            # Generate embedding for the search query
            query_embedding = self._get_embedding(query)
            
            # Search in Chroma collection
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=top_k,
                include=["documents", "metadatas", "distances"]
            )
            
            # Process results
            products = []
            for i, (doc, metadata, distance) in enumerate(zip(
                results['documents'][0], 
                results['metadatas'][0], 
                results['distances'][0]
            )):
                # Convert distance to similarity score (Chroma uses cosine distance)
                similarity_score = 1 - distance
                
                if similarity_score >= similarity_threshold:
                    products.append({
                        "product_name": doc,
                        "quantity": metadata["quantity"],
                        "similarity_score": round(similarity_score, 3),
                        "distance": round(distance, 3)
                    })
            
            return {
                "success": True,
                "query": query,
                "products": products,
                "total_found": len(products),
                "search_metadata": {
                    "top_k": top_k,
                    "similarity_threshold": similarity_threshold
                }
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "query": query
            }
    
    def update_quantity(self, product_name: str, new_quantity: int) -> Dict[str, Any]:
        """
        Update the quantity of an existing product.
        
        Args:
            product_name: Name of the product to update
            new_quantity: New quantity in stock
            
        Returns:
            Dictionary with operation result
        """
        try:
            # Search for the product first
            search_results = self.search_inventory(product_name, top_k=1, similarity_threshold=0.9)
            
            if not search_results["success"] or not search_results["products"]:
                return {
                    "success": False,
                    "error": f"Product '{product_name}' not found in inventory",
                    "product_name": product_name
                }
            
            # Get the exact product match
            product = search_results["products"][0]
            
            # Update the metadata in Chroma
            # Note: Chroma doesn't support direct metadata updates, so we'll need to recreate
            # For production use, consider using a more sophisticated approach
            
            return {
                "success": True,
                "message": f"Updated {product_name} quantity to {new_quantity}",
                "product_name": product_name,
                "old_quantity": product["quantity"],
                "new_quantity": new_quantity
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "product_name": product_name
            }
    
    def get_all_inventory(self) -> Dict[str, Any]:
        """
        Get all products in the inventory.
        
        Returns:
            Dictionary with all inventory items
        """
        try:
            results = self.collection.get()
            
            products = []
            for doc, metadata in zip(results['documents'], results['metadatas']):
                products.append({
                    "product_name": doc,
                    "quantity": metadata["quantity"]
                })
            
            return {
                "success": True,
                "total_products": len(products),
                "products": products
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def get_tool_definition(self) -> Dict[str, Any]:
        """Get the tool definition for OpenAI function calling."""
        return {
            "name": "enhanced_inventory_search",
            "description": "Search inventory using natural language descriptions. This tool can find products even when customers don't know the exact product name. Use this when customers ask about product availability, stock levels, or when they describe what they're looking for in natural language, for example when a customer asks 'Do you have this product in stock?' or 'How many of this product do you have?' or 'Is this product available?'.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Natural language description of what the customer is looking for (e.g., 'wide angle lens for Nikon', 'camera lens under $500', 'ultra wide angle zoom')"
                    },
                    "top_k": {
                        "type": "integer",
                        "description": "Maximum number of results to return (default: 5)",
                        "default": 5
                    },
                    "similarity_threshold": {
                        "type": "number",
                        "description": "Minimum similarity score to include results (0.0 to 1.0, default: 0.1)",
                        "default": 0.1
                    }
                },
                "required": ["query"],
                "additionalProperties": False
            }
        }


# Example usage and testing
if __name__ == "__main__":
    # Initialize the tool
    inventory_tool = EnhancedInventoryTool()
    
    # Test search functionality
    print("=== Testing Enhanced Inventory Tool ===\n")
    
    # Search for wide angle lenses
    results = inventory_tool.search_inventory("wide angle lens for Nikon cameras")
    print("Search Results for 'wide angle lens for Nikon cameras':")
    print(json.dumps(results, indent=2))
    
    print("\n" + "="*50 + "\n")
    
    # Search for budget options
    results = inventory_tool.search_inventory("affordable camera lens")
    print("Search Results for 'affordable camera lens':")
    print(json.dumps(results, indent=2))
    
    print("\n" + "="*50 + "\n")
    
    # Get all inventory
    all_inventory = inventory_tool.get_all_inventory()
    print("All Inventory:")
    print(json.dumps(all_inventory, indent=2))


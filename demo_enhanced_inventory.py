#!/usr/bin/env python3
"""
Demo script for the Enhanced Inventory Tool.

This script demonstrates the capabilities of the enhanced inventory system
using Chroma vector database and local embeddings for semantic search.
"""

import sys
import os
import json

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from tools.enhanced_inventory_tool import EnhancedInventoryTool


def main():
    """Main demo function."""
    print("🚀 Enhanced Inventory Tool Demo")
    print("=" * 50)
    
    # Initialize the enhanced inventory tool
    print("Initializing enhanced inventory system...")
    inventory_tool = EnhancedInventoryTool()
    print("✅ System initialized successfully!")
    
    print("\n📊 Current Inventory:")
    all_inventory = inventory_tool.get_all_inventory()
    if all_inventory["success"]:
        for product in all_inventory["products"]:
            print(f"  • {product['product_name']} - Qty: {product['quantity']}")
    
    print("\n🔍 Testing Semantic Search Capabilities:")
    print("-" * 40)
    
    # Test various search queries with lower similarity threshold
    test_queries = [
        "wide angle lens for Nikon",
        "affordable camera lens",
        "ultra wide angle zoom",
        "professional photography equipment",
        "compact travel camera",
        "weather sealed lens"
    ]
    
    for query in test_queries:
        print(f"\nQuery: '{query}'")
        results = inventory_tool.search_inventory(query, top_k=3, similarity_threshold=0.3)
        
        if results["success"] and results["products"]:
            print(f"  Found {len(results['products'])} relevant products:")
            for product in results["products"]:
                print(f"    • {product['product_name']} (Qty: {product['quantity']}, Similarity: {product['similarity_score']:.3f})")
        else:
            print("  No relevant products found.")
    
    print("\n➕ Adding New Products:")
    print("-" * 40)
    
    # Add some new products
    new_products = {
        "Canon EOS R5 Mirrorless Camera": 15,
        "Sony A7 IV Full-Frame Camera": 8,
        "Nikon Z6 II Mirrorless Camera": 12,
        "DJI Air 2S Drone": 6,
        "GoPro Hero 10 Black": 20
    }
    
    for product_name, quantity in new_products.items():
        result = inventory_tool.add_product(product_name, quantity)
        if result["success"]:
            print(f"  ✅ Added: {product_name} - Qty: {quantity}")
        else:
            print(f"  ❌ Failed to add: {product_name} - {result['error']}")
    
    print("\n🔍 Testing Enhanced Search with New Products:")
    print("-" * 40)
    
    # Test semantic search with new products
    enhanced_queries = [
        "mirrorless camera",
        "drone for photography",
        "action camera",
        "full frame camera"
    ]
    
    for query in enhanced_queries:
        print(f"\nQuery: '{query}'")
        results = inventory_tool.search_inventory(query, top_k=5, similarity_threshold=0.3)
        
        if results["success"] and results["products"]:
            print(f"  Found {len(results['products'])} relevant products:")
            for product in results["products"]:
                print(f"    • {product['product_name']} (Qty: {product['quantity']}, Similarity: {product['similarity_score']:.3f})")
        else:
            print("  No relevant products found.")
    
    print("\n🔍 Testing with Different Similarity Thresholds:")
    print("-" * 40)
    
    # Test the same query with different thresholds
    query = "wide angle lens"
    print(f"\nQuery: '{query}' with different thresholds:")
    
    for threshold in [0.1, 0.3, 0.5, 0.7, 0.9]:
        results = inventory_tool.search_inventory(query, top_k=5, similarity_threshold=threshold)
        print(f"  Threshold {threshold}: Found {len(results['products'])} products")
        if results["products"]:
            top_product = results["products"][0]
            print(f"    Top result: {top_product['product_name']} (Similarity: {top_product['similarity_score']:.3f})")
    
    print("\n📋 Tool Definition for OpenAI:")
    print("-" * 40)
    tool_def = inventory_tool.get_tool_definition()
    print(json.dumps(tool_def, indent=2))
    
    print("\n🎉 Demo completed successfully!")
    print("\nThe enhanced inventory tool can now:")
    print("  • Understand natural language queries")
    print("  • Find products using semantic similarity")
    print("  • Handle fuzzy matching and partial descriptions")
    print("  • Integrate with OpenAI function calling")
    print("  • Store and retrieve vector embeddings locally")


if __name__ == "__main__":
    main()

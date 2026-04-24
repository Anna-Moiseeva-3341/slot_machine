import sys
import time
import random
from pathlib import Path 
sys.path.append(str(Path(__file__).parent.parent / 'src'))
from avl_tree import insert as avl_insert, find_score as avl_find, higher_scores as avl_higher
from hash_table import HashTable

def generate_random_scores(size):
    return [random.randint(0, 10_000) for _ in range(size)]

def test_insert_performance():
    sizes = [1_000, 10_000, 50_000]
    for size in sizes:
        scores = generate_random_scores(size)    
        start_time = time.perf_counter()
        avl_root = None
        for score in scores:
            avl_root = avl_insert(avl_root, score)
        avl_time = time.perf_counter() - start_time
        start_time = time.perf_counter()
        hash_table = HashTable()
        for score in scores:
            hash_table.insert(score)
        hash_time = time.perf_counter() - start_time
        print(f"\nInsert Test (size={size}):")
        print(f"AVL Tree: {avl_time:.4f} seconds")
        print(f"Hash Table: {hash_time:.4f} seconds")        

def test_find_performance():
    sizes = [1_000, 10_000, 50_000]
    for size in sizes:
        scores = generate_random_scores(size)
        test_values = generate_random_scores(1000) 
        avl_root = None
        hash_table = HashTable()
        for score in scores:
            avl_root = avl_insert(avl_root, score)
            hash_table.insert(score)
        start_time = time.perf_counter()
        for value in test_values:
            avl_find(avl_root, value)
        avl_time = time.perf_counter() - start_time
        start_time = time.perf_counter()
        for value in test_values:
            hash_table.find_score(value)
        hash_time = time.perf_counter() - start_time
        print(f"\nFind Test (size={size}):")
        print(f"AVL Tree: {avl_time:.4f} seconds")
        print(f"Hash Table: {hash_time:.4f} seconds")       

def test_higher_scores_performance():
    sizes = [1_000, 10_000, 50_000]
    for size in sizes:
        scores = generate_random_scores(size)
        avl_root = None
        hash_table = HashTable()
        for score in scores:
            avl_root = avl_insert(avl_root, score)
            hash_table.insert(score)
        test_value = scores[len(scores)//2]  
        start_time = time.perf_counter()
        avl_higher(avl_root, test_value, [])
        avl_time = time.perf_counter() - start_time
        start_time = time.perf_counter()
        hash_table.get_higher_scores(test_value)
        hash_time = time.perf_counter() - start_time
        print(f"\nHigher Scores Test (size={size}):")
        print(f"AVL Tree: {avl_time:.4f} seconds")
        print(f"Hash Table: {hash_time:.4f} seconds")        

if __name__ == "__main__":
    test_insert_performance()
    test_find_performance() 
    test_higher_scores_performance()
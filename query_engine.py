import time
import sys
import os
import pandas as pd
from typing import List, Dict, Any, Tuple

current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)

from storage import Storage

class QueryEngine:
    def __init__(self, storage_instance: Storage):
        self.storage = storage_instance
        self.is_ready = self.storage.is_loaded

    def get_record_by_id(self, user_id: int) -> Any:
        start_time = time.perf_counter()
        record = self.storage.get_user_by_id(user_id)
        end_time = time.perf_counter()
        
        if record:
            time_ms = (end_time - start_time) * 1000
            print(f"Record {user_id} found in {time_ms:.3f} ms (O(1) Hash Map lookup).")
        return record

    def search_by_index_score(self, min_age: int, max_age: int = None, return_time: bool = False) -> Any:
        if max_age is None:
            max_age = min_age
            
        start_time = time.perf_counter()
        results = self.storage.search_by_age_range(min_age, max_age)
        end_time = time.perf_counter()
        
        time_ms = (end_time - start_time) * 1000
        
        if not return_time:
            print(f"Found {len(results)} record(s) with age={min_age} in {time_ms:.3f} ms (O(log N) AVL Tree lookup).")
            return results
        else:
            return results, time_ms

    def compare_linear_search_by_age_range(self, min_age: int, max_age: int) -> None:
        print(f"--- Performance Comparison for Age Range [{min_age}, {max_age}] ---")
        
        start_time_linear = time.perf_counter()
        results_linear = self.storage.linear_search_by_age_range(min_age, max_age)
        end_time_linear = time.perf_counter()
        time_linear_ms = (end_time_linear - start_time_linear) * 1000
        print(f"Linear Search: {len(results_linear):,} records found in {time_linear_ms:.3f} ms (O(N) complexity).")
        
        start_time_indexed = time.perf_counter()
        results_indexed = self.storage.search_by_age_range(min_age, max_age)
        end_time_indexed = time.perf_counter()
        time_indexed_ms = (end_time_indexed - start_time_indexed) * 1000
        print(f"AVL Tree Search: {len(results_indexed):,} records found in {time_indexed_ms:.3f} ms (O(log N + K) complexity).")
        
        if time_linear_ms > 0:
            speed_ratio = time_linear_ms / time_indexed_ms
            print(f"Conclusion: AVL Tree is {speed_ratio:.1f}x faster than Linear Search.")
        else:
            print("Conclusion: Linear Search time was too fast for comparison (0 ms).")


    def find_shortest_path_timed(self, user_a_id: int, user_b_id: int) -> Tuple[List[int], float]:
        """Finds shortest path between two users and returns the path and time taken."""
        start_time = time.perf_counter()
        path = self.storage.find_shortest_path(user_a_id, user_b_id)
        end_time = time.perf_counter()
        time_s = end_time - start_time
        return path, time_s
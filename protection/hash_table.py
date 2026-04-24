class HashTable:
    def __init__(self, size=1024):
        self.size = size
        self.table = [None] * size
        self.count = 0
        
    def hash_func(self, score):
        return score % self.size
    
    def probe(self, score, start_index):
        i = 0
        while i < self.size:
            index = (start_index + i) % self.size
            if self.table[index] is None or self.table[index] == -1 or self.table[index] == score:
                return index
            i += 1
        return None
    
    def find_slot(self, score):
        start_index = self.hash_func(score)
        return self.probe(score, start_index)
    
    def resize(self):
        if self.count > self.size * 0.75:
            old_table = self.table
            old_size = self.size
            
            self.size *= 2
            self.table = [None] * self.size
            self.count = 0
            
            for item in old_table:
                if item is not None and item != -1: 
                    self.insert(item)
    
    def insert(self, score):
        if self.score_exists(score):
            return False
            
        self.resize()
        index = self.find_slot(score)
        
        if index is not None:
            if self.table[index] is None or self.table[index] == -1:
                self.table[index] = score
                self.count += 1
                return True
        return False
    
    def score_exists(self, score):
        index = self.find_slot(score)
        return index is not None and self.table[index] == score
    
    def find_score(self, value):
        if self.count == 0:
            return None
            
        if self.score_exists(value):
            return value
            
        closest = None
        min_diff = float('inf')
        
        for item in self.table:
            if item is not None and item != -1:  
                curr_diff = abs(item - value)
                if curr_diff < min_diff or (curr_diff == min_diff and item > closest):
                    min_diff = curr_diff
                    closest = item
                    
        return closest
    
    def bubble_sort(self, arr):
        n = len(arr)
        for i in range(n):
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr
    
    def get_higher_scores(self, value):
        higher = []
        for item in self.table:
            if item is not None and item != -1 and item > value: 
                higher.append(item)
        return self.bubble_sort(higher)
    
    def get_all_scores(self):
        scores = [item for item in self.table if item is not None and item != -1]
        return self.bubble_sort(scores)
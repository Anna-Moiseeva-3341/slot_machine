class AVLNode:
    def __init__(self, score):
        self.score = score 
        self.left = None 
        self.right = None 
        self.height = 1  

def get_height(node):
    return node.height if node else 0 
    
def update_height(node):
    node.height = 1 + max(get_height(node.left), get_height(node.right))
    
def get_balance(node):
    return get_height(node.left) - get_height(node.right) 
    
def right_rotate(root):
    left_child = root.left 
    T2 = left_child.right
    left_child.right = root 
    root.left = T2 
    update_height(root)
    update_height(left_child)
    return left_child 

def left_rotate(root):
    right_child = root.right 
    T2 = right_child.left 
    right_child.left = root 
    root.right = T2 
    update_height(root)
    update_height(right_child)
    return right_child 

def all_rotates(root):
    balance = get_balance(root)
    if balance > 1 and get_balance(root.left) >= 0:
        return right_rotate(root)
    if balance > 1 and get_balance(root.left) < 0:
        root.left = left_rotate(root.left)
        return right_rotate(root)
    if balance < -1 and get_balance(root.right) <= 0:
        return left_rotate(root)
    if balance < -1 and get_balance(root.right) > 0:
        root.right = right_rotate(root.right)
        return left_rotate(root)
    return root 

def insert(root, new_score):
    if not root:
        return AVLNode(new_score) 
    
    if new_score < root.score:
        root.left = insert(root.left, new_score)
    elif new_score > root.score:
        root.right = insert(root.right, new_score)
    else:
        return root
    update_height(root)
    return all_rotates(root)

def find_score(root, value):
    if root is None:
        return None 
    
    closest = root.score
    
    while root is not None:
        curr_diff = abs(root.score - value)
        best_diff = abs(closest - value)

        if curr_diff < best_diff or (curr_diff == best_diff and root.score > closest):
            closest = root.score
        if value == root.score:
            return root.score
        elif value < root.score:
            root = root.left
        else:
            root = root.right
            
    return closest

def score_in_tree(root, value):
    res = find_score(root, value)
    if res == value:
        return True 
    return False 

def higher_scores(root, value, res=None):
    if root:
        if root.score > value:
            higher_scores(root.left, value, res)
            res.append(root.score)
        higher_scores(root.right, value, res)
    return res  
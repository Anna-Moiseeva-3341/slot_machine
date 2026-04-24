import pytest
from avl_tree import *

def test_insert_mixed_order():
    values = [300, 100, 500, 200, 400]
    root = None
    for val in values:
        root = insert(root, val)
    
    assert root.score == 300
    assert root.left.score == 100
    assert root.right.score == 500
    assert root.left.right.score == 200
    assert root.right.left.score == 400
    
def test_negatives():
    root = None
    values = [-100, -300, -200, -400]
    for val in values:
        root = insert(root, val)
    
    result = []
    higher_scores(root, -250, result)
    assert result == [-200, -100]

def test_find_score():
    root = None
    values = [100, 200, 300, 400, 500]
    for val in values:
        root = insert(root, val)
    
    assert find_score(root, 50) == 100
    assert find_score(root, 550) == 500
    assert find_score(root, 250) == 300

def test_higher_scores_edge_cases():
    root = None
    values = [100, 200, 300]
    for val in values:
        root = insert(root, val)
    
    result = []
    assert higher_scores(root, 50, result) == [100, 200, 300]
    
    result = []
    assert higher_scores(root, 350, result) == []
    
    result = []
    assert higher_scores(root, 200, result) == [300]

def test_score_in_tree():
    root = None
    values = [100, 200, 300, 400, 500]
    for val in values:
        root = insert(root, val)
    
    assert score_in_tree(root, 100) == True
    assert score_in_tree(root, 300) == True
    assert score_in_tree(root, 500) == True
    assert score_in_tree(root, 250) == False
    assert score_in_tree(root, 50) == False
    assert score_in_tree(root, 550) == False
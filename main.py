from list_lib import slice, splice, push
from visualizer import visualize_and_run, animate_list_growth
from sort_visualizer import bubble_sort_visualizer, selection_sort_visualizer, insertion_sort_visualizer
from binary_visualizer import binary_search_visualizer

import sys, os
sys.path.append(os.path.dirname(__file__))

import os
print("Working dir:", os.getcwd())

import os
print("Files in folder:", os.listdir())

lst = [1, 2, 3, 4, 5]

# dokaz da graf radi
visualize_and_run(push, lst, 10, 20)

visualize_and_run(splice, lst, 2, 1, 99, 100)

rez = visualize_and_run(slice, lst, 1, 4)
print("Rezultat slice:", rez)

# animacija liste
animate_list_growth([1, 3, 2, 5, 7, 10])

# Implement your Node class here
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

"""
Design Memo

A stack is suitable for undo/redo because it follows the Last-In, First-Out (LIFO) order. 
In an undo system, the most recent action executed must be reverted first, and a stack 
provides just that action. Actions are pushed onto the stack as they occur, and when 
an undo operation is required, the top element is popped, restoring the previous state. 
For undo, a second stack can be used to store undone operations, so they can be reapplied 
in the correct order. This makes stacks the most natural and efficient data structure 
to use with undo and redo.

A queue would be better suited to the help desk because it follows the First-In, First-Out 
(FIFO) system. The very first request that comes in should be the first one solved, 
just like people waiting in line wait in the order that they arrived. A stack would 
reverse this order and give priority to the last request, which would not be fair. 
A queue ensures that each customer or ticket is handled in the order it was received, 
being equitable and simulating real-world service systems.

The implementations are distinct from Python's built-in lists in that they're built 
using proprietary Node, Stack, and Queue classes. Python lists are lists that are 
dynamic arrays and can also simulate stacks and queues with operations such as append, 
pop, or insert. However, class implementations handle nodes and connections between the 
elements explicitly. This shows how the data is structured internally, unlike Python's 
list abstracting these details away. The node-based approach emphasizes how stacks and 
queues store things in order through pointers, while lists employ indexing and memory 
reallocations.
"""

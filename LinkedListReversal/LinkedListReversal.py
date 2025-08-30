from typing import List

class Node:
  def __init__(self, data):
    self.data = data
    self.next = None

node1 = Node(10)
node2 = Node(11)
node3 = Node(12)

node1.next = node2
node2.next = node3

def reverseLinkedList(head):
  prev = None
  ptr = head

  while ptr:
    # save the reference to next Node
    nxtNode = ptr.next
    # Reverse the current Node's Pointer
    ptr.next = prev
    #Move Pointers one step forward
    prev = ptr
    ptr = nxtNode
  return prev  # new head of reversed list

if __name__ == "__main__":
    new_head = reverseLinkedList(node1)
    print(new_head.data)
    # traverse reversed list
    current = new_head
    while current:
        print(current.data)
        current = current.next


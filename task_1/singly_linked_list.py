class Node:
    def __init__(self, data=None):
        self.data = data
        self.next_node = None


class LinkedList:
    def __init__(self):
        self.head_node = None

    def insert_at_end(self, data):
        new_entry = Node(data)
        if not self.head_node:
            self.head_node = new_entry
        else:
            last_node = self.head_node
            while last_node.next_node:
                last_node = last_node.next_node
            last_node.next_node = new_entry

    def print_list(self):
        iterator = self.head_node
        values = []
        while iterator:
            values.append(str(iterator.data))
            iterator = iterator.next_node
        print(" -> ".join(values) if values else "List is empty")

    def reverse(self):
        previous_node = None
        current_node = self.head_node

        while current_node:
            remaining_nodes = current_node.next_node
            current_node.next_node = previous_node
            previous_node = current_node
            current_node = remaining_nodes

        self.head_node = previous_node

    def insertion_sort(self):
        sorted_sublist_head = None
        unsorted_iterator = self.head_node

        while unsorted_iterator:
            next_to_process = unsorted_iterator.next_node
            sorted_sublist_head = self.insert_into_sorted_order(sorted_sublist_head, unsorted_iterator)
            unsorted_iterator = next_to_process

        self.head_node = sorted_sublist_head

    def insert_into_sorted_order(self, sorted_head, node_to_insert):
        if not sorted_head or node_to_insert.data <= sorted_head.data:
            node_to_insert.next_node = sorted_head
            return node_to_insert
        else:
            search_iterator = sorted_head
            while search_iterator.next_node and search_iterator.next_node.data < node_to_insert.data:
                search_iterator = search_iterator.next_node

            node_to_insert.next_node = search_iterator.next_node
            search_iterator.next_node = node_to_insert
            return sorted_head


def merge_sorted_lists(first_list, second_list):
    placeholder_node = Node()
    last_added_node = placeholder_node

    first_iterator = first_list.head_node
    second_iterator = second_list.head_node

    while first_iterator and second_iterator:
        if first_iterator.data <= second_iterator.data:
            last_added_node.next_node = first_iterator
            first_iterator = first_iterator.next_node
        else:
            last_added_node.next_node = second_iterator
            second_iterator = second_iterator.next_node
        last_added_node = last_added_node.next_node

    last_added_node.next_node = first_iterator if first_iterator else second_iterator

    merged_list = LinkedList()
    merged_list.head_node = placeholder_node.next_node
    return merged_list



llist = LinkedList()
for value in [10, 20, 30, 40]:
    llist.insert_at_end(value)

print("Original List:")
llist.print_list()

llist.reverse()
print()
print("After Reversing:")
llist.print_list()

unsorted_list = LinkedList()
for value in [15, 3, 22, 7, 1]:
    unsorted_list.insert_at_end(value)

print()
print("Unsorted List:")
unsorted_list.print_list()

unsorted_list.insertion_sort()
print()
print("After Insertion Sort:")
unsorted_list.print_list()

list_a = LinkedList()
for value in [1, 5, 10]:
    list_a.insert_at_end(value)

list_b = LinkedList()
for value in [2, 6, 12]:
    list_b.insert_at_end(value)

merged_result = merge_sorted_lists(list_a, list_b)
print()
print("Merged Sorted Lists:")
merged_result.print_list()
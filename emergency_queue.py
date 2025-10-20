class Patient:
    def __init__(self, name, urgency):
        self.name = name
        self.urgency = urgency


class MinHeap:
    def __init__(self):
        self.data = []

    
    def heapify_up(self, index):
        while index > 0:
            parent_index = (index - 1) // 2
            current_task = self.data[index] 
            parent_task = self.data[parent_index]

            if current_task.urgency < parent_task.urgency:
        # Swap the items position in the list 
                temp = self.data[index]
                self.data[index] = self.data[parent_index]
                self.data[parent_index] = temp

        # Move up the heap
                index = parent_index
            else: 
                break

    def heapify_down(self, index):
    # Calculate the index of the left and right child 
        left = 2 * index + 1
        right = 2 * index + 2
        smallest = index  # Assume current index has the smallest priority

    # Check if the left child exists and has a smaller priority than current smallest
        if left < len(self.data) and self.data[left].urgency < self.data[smallest].urgency:
            smallest = left

    # Check if the right child exists and has a smaller priority than current smallest
        if right < len(self.data) and self.data[right].urgency < self.data[smallest].urgency:
            smallest = right

    # If the smallest is not the current index, we need to swap and continue. Otherwise, the function stops
        if smallest != index:
      # Swap current task with the task that has smaller priority
            temp = self.data[index]
            self.data[index] = self.data[smallest]
            self.data[smallest] = temp
      
      # Recursively heapify the affected subtree
            self.heapify_down(smallest)

    def insert(self, doctor):
        self.data.append(doctor)
        self.heapify_up(len(self.data)-1)

    def print_heap(self):
        print("\nCurrent Queue:")
        for task in self.data:
            print(f"-{task.name} (Priority: {task.urgency})")
    
    def peek(self):
        if not self.data:
            print("The queue is empty")
            return None
        return self.data[0]
    
    def remove_min(self):
        if not self.data:
            print("The queue is empty")
            return None
        if len(self.data) == 1:
            return self.data.pop()
        min_value = self.data[0] # Get the value to return
        self.data[0] = self.data.pop() # Place last item as the root
        self.heapify_down(0) # Restore the heap order
        return min_value # Return the minimum value 




# Test your MinHeap class here including edge cases
heap = MinHeap()
heap.insert(Patient("Jordan", 3))
heap.insert(Patient("Taylor", 1))
heap.insert(Patient("Avery", 5))

heap.print_heap()

next_up = heap.peek()
print(f"Next up: {next_up.name}, {next_up.urgency}")

served = heap.remove_min()
print(f"Served: {served.name}")
heap.print_heap()
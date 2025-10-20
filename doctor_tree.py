class DoctorNode:
    def __init__(self,name):
        self.name = name
        self.left = None
        self.right = None


class DoctorTree:
    def __init__(self):
        self.root = None

    def insert(self, parent_name, child_name, side, current_node = None):
        if self.root is None:
            print("Tree is empty. Please add a Doctor Lead first")
            return False
        if current_node is None:
            current_node = self.root

        if current_node.name == parent_name:
            if side == "left" and current_node.left is None:
                current_node.left = DoctorNode(child_name)
                print(f"Added {child_name} under {parent_name}")
            elif side == "right" and current_node.right is None:
                current_node.right = DoctorNode(child_name)
                print(f"Added {child_name} under {parent_name}")
            else:
                print(f"{parent_name} already has a {side} subordinate")
            return True
    
        found = False
        if current_node.left:
            found = self.insert(parent_name, child_name, side, current_node.left) or found
        if current_node.right:
            found = self.insert(parent_name, child_name, side, current_node.right) or found
        if not found and current_node == self.root:
            print(f"Structure does not have {parent_name}")
        return found
    
    def preorder(self, node):
        if node is None: # Base case, we've reached a leaf
            return []
        result = [node.name]
        # Recursive cases to append list 
        result += self.preorder(node.left)
        result += self.preorder(node.right)
        # Return the result
        return result
    def inorder(self, node):
        if node is None: # Base case, we've reached a leaf
            return []
        result = []
        result += self.inorder(node.left)
        result.append(node.name)
        result += self.inorder(node.right)

        return result
    
    def postorder(self, node):
        if node is None: # Base case, we've reached a leaf
            return []
        result = []
        result += self.postorder(node.left)
        result += self.postorder(node.right)
        result.append(node.name)

        return result


# Test your DoctorTree and DoctorNode classes here
tree = DoctorTree()
tree.root = DoctorNode("Dr. Croft") 
# Insert values
tree.insert("Dr. Croft", "Dr. Goldsmith", "right") 
tree.insert("Dr. Croft", "Dr. Phan", "left")
tree.insert("Dr. Phan", "Dr. Carson", "right") 
tree.insert("Dr. Phan", "Dr. Morgan", "left")

#Edge cases
tree.insert("Dr. Croft", "Dr. Johnson", "right")
tree.insert("Dr. Harry", "Dr. Mansion", "left")

print(tree.preorder(tree.root))
print(tree.inorder(tree.root))
print(tree.postorder(tree.root))
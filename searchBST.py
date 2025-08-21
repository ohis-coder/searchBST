def searchBST(self, root, val):
    result = []

    if root is None:
        return result
    
    if val < root.val:
        root = root.left
    else:
        root = root.right

    if root.val is val:
        result.append(root.val)
        result.append(root.left.val)
        result.append(root.right.val)
        return result

    self.searchBST(root.left, val)
    self.searchBST(root.right, val)

        
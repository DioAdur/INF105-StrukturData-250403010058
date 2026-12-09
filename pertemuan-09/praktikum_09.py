"""Praktikum 09 - Binary Tree Kustom, Traversal DFS & BFS (INF105)."""

from custom_queue import LinkedQueue


class TreeNode:
    """Representasi simpul tunggal pada Binary Tree."""

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    """Implementasi Binary Tree Kustom dari Nol."""

    def __init__(self, root_data=None):
        self.root = TreeNode(root_data) if root_data is not None else None

    # ------------------ Properti Struktural (Tugas 1) ------------------
    def get_height(self, node):
        """Tinggi pohon (jumlah edge terpanjang). Kosong = -1, root saja = 0."""
        if node is None:
            return -1
        left_height = self.get_height(node.left)
        right_height = self.get_height(node.right)
        return 1 + max(left_height, right_height)

    def count_nodes(self, node):
        """Menghitung jumlah total simpul dalam pohon."""
        if node is None:
            return 0
        return 1 + self.count_nodes(node.left) + self.count_nodes(node.right)

    def count_leaves(self, node):
        """Menghitung jumlah simpul daun (simpul tanpa anak)."""
        if node is None:
            return 0
        if node.left is None and node.right is None:
            return 1
        return self.count_leaves(node.left) + self.count_leaves(node.right)

    # ------------------------ DFS (Tugas 2) ----------------------------
    def preorder_traversal(self, node, result=None):
        """Penelusuran NLR (Node -> Left -> Right)."""
        if result is None:
            result = []
        if node is not None:
            result.append(node.data)
            self.preorder_traversal(node.left, result)
            self.preorder_traversal(node.right, result)
        return result

    def inorder_traversal(self, node, result=None):
        """Penelusuran LNR (Left -> Node -> Right)."""
        if result is None:
            result = []
        if node is not None:
            self.inorder_traversal(node.left, result)
            result.append(node.data)
            self.inorder_traversal(node.right, result)
        return result

    def postorder_traversal(self, node, result=None):
        """Penelusuran LRN (Left -> Right -> Node)."""
        if result is None:
            result = []
        if node is not None:
            self.postorder_traversal(node.left, result)
            self.postorder_traversal(node.right, result)
            result.append(node.data)
        return result

    # ------------------------ BFS (Tugas 3) -----------------------------
    def level_order_traversal(self):
        """Penelusuran BFS (level demi level) memakai LinkedQueue kustom."""
        if self.root is None:
            return []
        result = []
        queue = LinkedQueue()
        queue.enqueue(self.root)
        while not queue.is_empty():
            current = queue.dequeue()
            result.append(current.data)
            if current.left is not None:
                queue.enqueue(current.left)
            if current.right is not None:
                queue.enqueue(current.right)
        return result


def calculate_total_size(node):
    """Total ukuran direktori (KB) dengan pola Post-Order (LRN).

    Data setiap simpul berupa tuple (nama, ukuran_kb). Ukuran anak-anak
    dihitung lebih dulu, baru ditambahkan ke ukuran simpul itu sendiri.
    """
    if node is None:
        return 0
    left_size = calculate_total_size(node.left)
    right_size = calculate_total_size(node.right)
    return left_size + right_size + node.data[1]


def build_tree_from_traversal(preorder_list, inorder_list):
    """Merekonstruksi Binary Tree dari urutan Pre-Order dan In-Order."""
    if not preorder_list or not inorder_list:
        return None

    # Elemen pertama Pre-Order selalu merupakan Root
    root_val = preorder_list[0]
    root = TreeNode(root_val)

    # Indeks Root pada In-Order membagi subtree kiri & kanan
    mid_idx = inorder_list.index(root_val)

    root.left = build_tree_from_traversal(
        preorder_list[1:mid_idx + 1],
        inorder_list[:mid_idx]
    )
    root.right = build_tree_from_traversal(
        preorder_list[mid_idx + 1:],
        inorder_list[mid_idx + 1:]
    )
    return root


def build_sample_tree():
    """Membangun pohon contoh Tugas 1 (A, B, C, D, E, F)."""
    tree = BinaryTree('A')
    tree.root.left = TreeNode('B')
    tree.root.right = TreeNode('C')
    tree.root.left.left = TreeNode('D')
    tree.root.left.right = TreeNode('E')
    tree.root.right.right = TreeNode('F')
    return tree


def build_directory_tree():
    """Membangun hierarki direktori studi kasus (ukuran dalam KB)."""
    root = TreeNode(("Root", 0))
    root.left = TreeNode(("Dokumen", 0))
    root.right = TreeNode(("Media", 0))
    root.left.left = TreeNode(("Skripsi.pdf", 2400))
    root.left.right = TreeNode(("Laporan.docx", 600))
    root.right.left = TreeNode(("Video_Demo.mp4", 15000))
    return root


if __name__ == "__main__":
    # ----- Tugas 1 -----
    tree = build_sample_tree()
    print("=== Tugas 1: Properti Struktural ===")
    print("Tinggi pohon  :", tree.get_height(tree.root))
    print("Jumlah simpul :", tree.count_nodes(tree.root))
    print("Jumlah daun   :", tree.count_leaves(tree.root))

    # ----- Tugas 2 -----
    print("\n=== Tugas 2: Traversal DFS ===")
    print("Pre-Order  :", tree.preorder_traversal(tree.root))
    print("In-Order   :", tree.inorder_traversal(tree.root))
    print("Post-Order :", tree.postorder_traversal(tree.root))

    dir_root = build_directory_tree()
    print("Total ukuran direktori Root:", calculate_total_size(dir_root), "KB")

    # ----- Tugas 3 -----
    print("\n=== Tugas 3: BFS & Rekonstruksi ===")
    print("Level-Order:", tree.level_order_traversal())

    pre_seq = ['A', 'B', 'D', 'E', 'C', 'F']
    in_seq = ['D', 'B', 'E', 'A', 'C', 'F']
    rebuilt = BinaryTree()
    rebuilt.root = build_tree_from_traversal(pre_seq, in_seq)
    post_result = rebuilt.postorder_traversal(rebuilt.root)
    print("Post-Order hasil rekonstruksi:", post_result)
    print("Sesuai ['D','E','B','F','C','A']?",
          post_result == ['D', 'E', 'B', 'F', 'C', 'A'])

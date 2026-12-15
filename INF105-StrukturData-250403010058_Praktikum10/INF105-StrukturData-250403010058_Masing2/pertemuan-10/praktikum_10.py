"""Praktikum 10 INF105 Struktur Data.

Implementasi Binary Search Tree (BST) kustom dan simulasi rotasi AVL.

Nama  : Gregorius Claudio Febrian Adur
NIM   : 250403010058
"""


class BSTNode:
    """Representasi satu simpul pada Binary Search Tree di memori Heap."""

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    """Implementasi Binary Search Tree (BST) Kustom dari Nol."""

    def __init__(self):
        self.root = None

    # ------------------------------------------------------------------
    # Tugas 1: insert, search, inorder
    # ------------------------------------------------------------------
    def insert(self, key):
        """Antarmuka publik untuk menyisipkan kunci baru ke BST."""
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if node is None:
            return BSTNode(key)
        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)
        return node

    def search(self, key):
        """Mencari apakah kunci ada di dalam BST. Mengembalikan True/False."""
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node, key):
        if node is None:
            return False
        if key == node.key:
            return True
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)

    def inorder_traversal(self):
        """Mengembalikan daftar kunci terurut ascending (L-N-R)."""
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)

    # ------------------------------------------------------------------
    # Tugas 2: delete
    # ------------------------------------------------------------------
    def find_min_node(self, node):
        """Mencari simpul dengan nilai kunci terkecil pada suatu subtree."""
        current = node
        while current is not None and current.left is not None:
            current = current.left
        return current

    def delete(self, key):
        """Antarmuka publik untuk menghapus simpul berdasarkan kunci."""
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node, key):
        if node is None:
            return None

        # 1. Telusuri posisi simpul yang akan dihapus
        if key < node.key:
            node.left = self._delete_recursive(node.left, key)
        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)
        else:
            # Simpul ditemukan! Tangani 3 kasus penghapusan:
            # Kasus 1 (0 anak) & Kasus 2 (1 anak kanan)
            if node.left is None:
                return node.right
            # Kasus 2 (1 anak kiri)
            elif node.right is None:
                return node.left

            # Kasus 3 (2 anak): Cari In-Order Successor di subtree kanan
            successor = self.find_min_node(node.right)
            node.key = successor.key
            node.right = self._delete_recursive(node.right, successor.key)
        return node

    # ------------------------------------------------------------------
    # Tugas 3: tinggi pohon & Balance Factor
    # ------------------------------------------------------------------
    def get_height(self, node):
        """Menghitung tinggi pohon (jumlah edge terpanjang). Kosong = -1."""
        if node is None:
            return -1
        return 1 + max(self.get_height(node.left),
                       self.get_height(node.right))

    def get_balance_factor(self, node):
        """Menghitung Balance Factor AVL = Height(Left) - Height(Right)."""
        if node is None:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)


# --- FUNGSI ROTASI AVL TREE ---
def right_rotate(z):
    """Melakukan Single Right Rotation untuk mengatasi kasus Left-Left
    (LL)."""
    y = z.left
    t3 = y.right

    # Lakukan rotasi pointer
    y.right = z
    z.left = t3

    return y


def left_rotate(z):
    """Melakukan Single Left Rotation untuk mengatasi kasus Right-Right
    (RR)."""
    y = z.right
    t2 = y.left

    # Lakukan rotasi pointer
    y.left = z
    z.right = t2

    return y


def print_tree(node, prefix="", is_left=True, is_root=True):
    """Mencetak struktur pohon secara visual (sisi kanan di atas)."""
    if node is None:
        return
    if is_root:
        kanan, kiri = prefix + "    ", prefix + "    "
        konektor = "── "
    else:
        kanan = prefix + ("│   " if is_left else "    ")
        kiri = prefix + ("    " if is_left else "│   ")
        konektor = ("└── " if is_left else "┌── ")
    print_tree(node.right, kanan, False, False)
    print(prefix + konektor + str(node.key))
    print_tree(node.left, kiri, True, False)


def tampilkan_info(judul, tree):
    """Mencetak tinggi pohon dan Balance Factor pada root."""
    print(f"{judul}")
    print(f"  Inorder        : {tree.inorder_traversal()}")
    print(f"  Tinggi pohon   : {tree.get_height(tree.root)}")
    print(f"  Balance Factor : {tree.get_balance_factor(tree.root)}")


def demo_tugas_1():
    print("=" * 60)
    print("TUGAS 1: Konstruksi BST (insert, search, inorder)")
    print("=" * 60)
    bst = BinarySearchTree()
    for val in [50, 30, 70, 20, 40, 60, 80]:
        bst.insert(val)
    print("Input          : [50, 30, 70, 20, 40, 60, 80]")
    print("Inorder        :", bst.inorder_traversal())
    print("search(40)     :", bst.search(40))
    print("search(99)     :", bst.search(99))
    print("\nStruktur pohon:")
    print_tree(bst.root)


def demo_tugas_2():
    print()
    print("=" * 60)
    print("TUGAS 2: Penghapusan simpul (delete) 3 kasus")
    print("=" * 60)
    bst = BinarySearchTree()
    for val in [50, 30, 70, 20, 40, 60, 80]:
        bst.insert(val)
    print("Awal                          :", bst.inorder_traversal())

    bst.delete(20)
    print("Hapus 20 (Kasus 1: leaf)      :", bst.inorder_traversal())

    bst.delete(30)
    print("Hapus 30 (Kasus 2: 1 anak)    :", bst.inorder_traversal())

    bst.delete(50)
    print("Hapus 50 (Kasus 3: 2 anak)    :", bst.inorder_traversal())
    print("Root baru (tree.root.key)     :", bst.root.key)
    print("\nStruktur pohon akhir:")
    print_tree(bst.root)


def demo_tugas_3():
    print()
    print("=" * 60)
    print("TUGAS 3: Skewed BST O(N) vs Balanced BST & Rotasi AVL")
    print("=" * 60)

    bst_balanced = BinarySearchTree()
    for val in [40, 20, 60, 10, 30, 50, 70]:
        bst_balanced.insert(val)
    tampilkan_info("[bst_balanced] input [40, 20, 60, 10, 30, 50, 70]",
                   bst_balanced)

    print()
    bst_skewed = BinarySearchTree()
    for val in [10, 20, 30, 40, 50, 60, 70]:
        bst_skewed.insert(val)
    tampilkan_info("[bst_skewed] input [10, 20, 30, 40, 50, 60, 70]",
                   bst_skewed)
    print("\nStruktur bst_skewed (miring ke kanan):")
    print_tree(bst_skewed.root)

    # --- Simulasi rotasi AVL pada pohon skewed ---
    print("\n--- Simulasi rotasi AVL pada bst_skewed ---")

    # Rotasi 1-3: left_rotate pada root sampai 40 menjadi root
    for langkah in range(1, 4):
        bst_skewed.root = left_rotate(bst_skewed.root)
        print(f"\nLeft rotate pada root (langkah {langkah}) -> "
              f"root = {bst_skewed.root.key}, "
              f"tinggi = {bst_skewed.get_height(bst_skewed.root)}, "
              f"BF = {bst_skewed.get_balance_factor(bst_skewed.root)}")

    # Sisi kiri (30-20-10) miring ke kiri -> right_rotate pada 30
    root = bst_skewed.root
    root.left = right_rotate(root.left)
    print("\nRight rotate pada simpul 30 (subtree kiri, kasus LL) -> "
          f"tinggi = {bst_skewed.get_height(root)}, "
          f"BF = {bst_skewed.get_balance_factor(root)}")

    # Sisi kanan (50-60-70) miring ke kanan -> left_rotate pada 50
    root.right = left_rotate(root.right)
    print("Left rotate pada simpul 50 (subtree kanan, kasus RR) -> "
          f"tinggi = {bst_skewed.get_height(root)}, "
          f"BF = {bst_skewed.get_balance_factor(root)}")

    print()
    tampilkan_info("[bst_skewed] SETELAH rotasi", bst_skewed)
    print("\nStruktur bst_skewed setelah rotasi (seimbang):")
    print_tree(bst_skewed.root)


if __name__ == "__main__":
    demo_tugas_1()
    demo_tugas_2()
    demo_tugas_3()

import unittest
from praktikum_10 import BSTNode, BinarySearchTree, left_rotate, right_rotate


class TestBSTAndAVL(unittest.TestCase):
    def setUp(self):
        self.bst = BinarySearchTree()
        for val in [50, 30, 70, 20, 40, 60, 80]:
            self.bst.insert(val)

    def test_insert_and_inorder(self):
        self.assertEqual(
            self.bst.inorder_traversal(),
            [20, 30, 40, 50, 60, 70, 80]
        )

    def test_search(self):
        self.assertTrue(self.bst.search(40))
        self.assertTrue(self.bst.search(80))
        self.assertFalse(self.bst.search(99))

    def test_delete_all_cases(self):
        # Kasus 1: Hapus leaf node (20)
        self.bst.delete(20)
        self.assertEqual(self.bst.inorder_traversal(), [30, 40, 50, 60, 70,
                                                        80])

        # Kasus 2: Hapus node 1 anak (30)
        self.bst.delete(30)
        self.assertEqual(self.bst.inorder_traversal(), [40, 50, 60, 70, 80])

        # Kasus 3: Hapus node 2 anak (50 - root)
        self.bst.delete(50)
        self.assertEqual(self.bst.root.key, 60)
        self.assertEqual(self.bst.inorder_traversal(), [40, 60, 70, 80])

    def test_skewed_vs_balanced_height(self):
        skewed = BinarySearchTree()
        for val in [10, 20, 30, 40]:
            skewed.insert(val)
        self.assertEqual(skewed.get_height(skewed.root), 3)
        self.assertEqual(skewed.get_balance_factor(skewed.root), -3)

    def test_avl_rotations(self):
        # Uji kasus Left-Left (30 -> 20 -> 10)
        root_ll = BSTNode(30)
        root_ll.left = BSTNode(20)
        root_ll.left.left = BSTNode(10)
        new_root = right_rotate(root_ll)
        self.assertEqual(new_root.key, 20)
        self.assertEqual(new_root.left.key, 10)
        self.assertEqual(new_root.right.key, 30)

        # Uji kasus Right-Right (10 -> 20 -> 30)
        root_rr = BSTNode(10)
        root_rr.right = BSTNode(20)
        root_rr.right.right = BSTNode(30)
        new_root_rr = left_rotate(root_rr)
        self.assertEqual(new_root_rr.key, 20)
        self.assertEqual(new_root_rr.left.key, 10)
        self.assertEqual(new_root_rr.right.key, 30)


if __name__ == '__main__':
    unittest.main()

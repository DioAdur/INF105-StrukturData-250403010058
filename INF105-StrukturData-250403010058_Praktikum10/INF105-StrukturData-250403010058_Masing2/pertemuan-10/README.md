# Laporan Praktikum 10 — Binary Search Tree Kustom & Simulasi Rotasi AVL

## Identitas Mahasiswa

| | |
|---|---|
| **Nama** | Gregorius Claudio Febrian Adur |
| **NIM** | 250403010058 |
| **Kelas** | A |
| **Mata Kuliah** | INF105 — Struktur Data |
| **Dosen Pengampu** | Abdul Aziz, M.Kom |

## Struktur Berkas

```
pertemuan-10/
├── README.md              # Dokumentasi output, diagram rotasi, & jawaban analisis
├── screenshot_program.png # Tangkapan layar hasil eksekusi
├── screenshot_unittest.png# Tangkapan layar hasil unittest
├── praktikum_10.py        # Implementasi BinarySearchTree & rotasi AVL
└── test_praktikum_10.py   # Pengujian otomatis (unittest)
```

## Cara Menjalankan

```bash
python praktikum_10.py
python -m unittest test_praktikum_10.py
```

## Hasil Eksekusi Program (`python praktikum_10.py`)

```text
============================================================
TUGAS 1: Konstruksi BST (insert, search, inorder)
============================================================
Input          : [50, 30, 70, 20, 40, 60, 80]
Inorder        : [20, 30, 40, 50, 60, 70, 80]
search(40)     : True
search(99)     : False

Struktur pohon:
        ┌── 80
    ┌── 70
    │   └── 60
── 50
    │   ┌── 40
    └── 30
        └── 20

============================================================
TUGAS 2: Penghapusan simpul (delete) 3 kasus
============================================================
Awal                          : [20, 30, 40, 50, 60, 70, 80]
Hapus 20 (Kasus 1: leaf)      : [30, 40, 50, 60, 70, 80]
Hapus 30 (Kasus 2: 1 anak)    : [40, 50, 60, 70, 80]
Hapus 50 (Kasus 3: 2 anak)    : [40, 60, 70, 80]
Root baru (tree.root.key)     : 60

Struktur pohon akhir:
        ┌── 80
    ┌── 70
── 60
    └── 40

============================================================
TUGAS 3: Skewed BST O(N) vs Balanced BST & Rotasi AVL
============================================================
[bst_balanced] input [40, 20, 60, 10, 30, 50, 70]
  Inorder        : [10, 20, 30, 40, 50, 60, 70]
  Tinggi pohon   : 2
  Balance Factor : 0

[bst_skewed] input [10, 20, 30, 40, 50, 60, 70]
  Inorder        : [10, 20, 30, 40, 50, 60, 70]
  Tinggi pohon   : 6
  Balance Factor : -6

Struktur bst_skewed (miring ke kanan):
                        ┌── 70
                    ┌── 60
                ┌── 50
            ┌── 40
        ┌── 30
    ┌── 20
── 10

--- Simulasi rotasi AVL pada bst_skewed ---

Left rotate pada root (langkah 1) -> root = 20, tinggi = 5, BF = -4

Left rotate pada root (langkah 2) -> root = 30, tinggi = 4, BF = -2

Left rotate pada root (langkah 3) -> root = 40, tinggi = 3, BF = 0

Right rotate pada simpul 30 (subtree kiri, kasus LL) -> tinggi = 3, BF = -1
Left rotate pada simpul 50 (subtree kanan, kasus RR) -> tinggi = 2, BF = 0

[bst_skewed] SETELAH rotasi
  Inorder        : [10, 20, 30, 40, 50, 60, 70]
  Tinggi pohon   : 2
  Balance Factor : 0

Struktur bst_skewed setelah rotasi (seimbang):
        ┌── 70
    ┌── 60
    │   └── 50
── 40
    │   ┌── 30
    └── 20
        └── 10
```

**Tangkapan layar hasil eksekusi:**

![Hasil eksekusi program](screenshot_program.png)

## Hasil Unit Test (`python -m unittest -v test_praktikum_10.py`)

```text
test_avl_rotations (test_praktikum_10.TestBSTAndAVL.test_avl_rotations) ... ok
test_delete_all_cases (test_praktikum_10.TestBSTAndAVL.test_delete_all_cases) ... ok
test_insert_and_inorder (test_praktikum_10.TestBSTAndAVL.test_insert_and_inorder) ... ok
test_search (test_praktikum_10.TestBSTAndAVL.test_search) ... ok
test_skewed_vs_balanced_height (test_praktikum_10.TestBSTAndAVL.test_skewed_vs_balanced_height) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.002s

OK
```

**Tangkapan layar hasil unittest:**

![Hasil unittest](screenshot_unittest.png)

## Ringkasan Hasil Eksperimen

| Pohon | Data masuk | Tinggi | Balance Factor root |
|---|---|---|---|
| `bst_balanced` | 40, 20, 60, 10, 30, 50, 70 | 2 | 0 |
| `bst_skewed` (sebelum rotasi) | 10, 20, 30, 40, 50, 60, 70 | 6 | -6 |
| `bst_skewed` (sesudah rotasi) | (sama) | 2 | 0 |

Pada penghapusan root 50 (2 anak), `tree.root.key` yang baru adalah **60**,
yaitu In-Order Successor (nilai terkecil di subtree kanan).

## Diagram Rotasi

**Left Rotation (kasus Right-Right)** — dipakai pada pohon skewed:

```text
    z                      y
     \                   / \
      y        ==>       z   T3
     / \                  \
   T2   T3                T2
```

Langkah yang dilakukan pada `bst_skewed` (10 → 20 → … → 70, tinggi 6):

```text
1) left_rotate di root, diulang 3x  -> root 40 (tinggi 3, BF 0)

          40
         /  \
       30    50
      /        \
    20          60
   /              \
 10                70

2) right_rotate pada 30 (LL)  -> subtree kiri menjadi 20 (10, 30)
3) left_rotate pada 50 (RR)   -> subtree kanan menjadi 60 (50, 70)

          40        <- tinggi 2, BF 0
        /    \
      20      60
     /  \    /  \
   10   30  50   70
```

**Right Rotation (kasus Left-Left)**:

```text
      z                  y
     /                  / \
    y       ==>        x   z
   / \                    /
  x   T3                T3
```

Ketiga langkah rotasi pertama menurunkan tinggi dari 6 → 5 → 4 → 3; dua rotasi
lanjutan pada subtree kiri (`right_rotate`) dan subtree kanan (`left_rotate`)
menurunkannya menjadi 2, sama dengan pohon seimbang. Urutan inorder tetap
`[10, 20, 30, 40, 50, 60, 70]`, sehingga properti BST tidak rusak.

## Jawaban Pertanyaan Analisis

### Analisis 1 — Mengapa `inorder_traversal()` selalu menghasilkan urutan ascending?

Properti BST menyatakan bahwa untuk setiap simpul, seluruh kunci di subtree
kiri **lebih kecil** dan seluruh kunci di subtree kanan **lebih besar** dari
kunci simpul tersebut. Penelusuran In-Order mengunjungi **Left → Node →
Right**: semua kunci yang lebih kecil (subtree kiri) dikunjungi lebih dulu,
kemudian simpul itu sendiri, lalu semua kunci yang lebih besar (subtree
kanan). Ini berlaku secara rekursif pada setiap subtree, sehingga hasil
akhirnya selalu terurut dari kecil ke besar. Urutan penyisipan hanya
mempengaruhi **bentuk** pohon (seimbang atau miring), bukan **hubungan
relatif** antar kunci. Aturan penempatan `key < node.key` ke kiri dan
`key > node.key` ke kanan selalu menjaga hubungan tersebut, sehingga
hasil In-Order tidak bergantung pada urutan input.

### Analisis 2 — Letak In-Order Predecessor dan alasan validitas BST tetap terjaga

**In-Order Predecessor** adalah simpul dengan kunci **terbesar di subtree
kiri**, yaitu simpul paling kanan (`right-most`) dari `node.left`. Ia adalah
kunci yang tepat berada sebelum simpul yang dihapus pada urutan In-Order,
sedangkan In-Order Successor adalah kunci yang tepat sesudahnya.

Menggantikan kunci simpul yang dihapus dengan salah satu dari keduanya tetap
menjaga validitas BST karena:

- **Predecessor** lebih besar dari semua kunci lain di subtree kiri
  (karena ia yang terbesar di sana) dan tetap lebih kecil dari semua kunci di
  subtree kanan (karena ia berasal dari subtree kiri).
- **Successor** lebih kecil dari semua kunci lain di subtree kanan dan tetap
  lebih besar dari semua kunci di subtree kiri.

Dalam kedua kasus, kunci pengganti berada tepat bersebelahan dengan kunci
yang dihapus pada urutan terurut, sehingga tidak ada kunci lain yang
"terlewati". Simpul asal predecessor/successor juga paling banyak punya satu
anak (predecessor tidak punya anak kanan, successor tidak punya anak kiri),
sehingga penghapusannya kembali menjadi Kasus 1 atau 2 yang sederhana.

### Analisis 3 — Mengapa `std::map` (C++) dan `TreeMap` (Java) memilih Red-Black Tree dibanding AVL Tree?

AVL Tree menjaga keseimbangan yang lebih ketat (selisih tinggi subtree
maksimal 1), sehingga pencarian sedikit lebih cepat. Namun, keseimbangan
ketat itu membuat operasi **insert dan delete lebih mahal**: setelah
modifikasi, AVL bisa membutuhkan rotasi di banyak level sepanjang jalur
ke root (khususnya pada `delete`, bisa sampai O(log N) rotasi). Red-Black Tree
memakai aturan warna yang lebih longgar (tinggi maksimal sekitar 2·log N) dan
menjamin **paling banyak 2 rotasi pada insert dan 3 rotasi pada delete**,
sisanya hanya pewarnaan ulang yang murah.

Pada penyimpanan key-value umum, operasi sisip dan hapus terjadi sebanding
dengan pencarian, sehingga biaya rata-rata keseluruhan Red-Black Tree lebih
baik. Ia tetap menjamin O(log N) untuk search, insert, dan delete pada kasus
terburuk. AVL lebih cocok bila beban kerjanya didominasi pembacaan dan
jarang berubah. Red-Black Tree adalah kompromi yang lebih seimbang untuk
pustaka standar serba guna.

## Alur Git

```bash
git status
git add pertemuan-10/
git commit -m "docs & feat(pertemuan-10): complete custom BST CRUD, AVL rotations, and unit tests"
git push origin main
```

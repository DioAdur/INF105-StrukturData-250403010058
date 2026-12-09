# Praktikum 09 - Binary Tree Kustom & Algoritma Traversal (DFS & BFS)

**Mata Kuliah:** INF105 - Struktur Data
**Dosen Pengampu:** Abdul Aziz, M.Kom

## Identitas Mahasiswa

| Data  | Isi |
|-------|-----|
| Nama  | Gregorius Claudio Febrian Adur |
| NIM   | 250403010058 |
| Kelas | A |

## Struktur Berkas

- `custom_queue.py` : LinkedQueue kustom (enqueue/dequeue O(1)) untuk BFS
- `praktikum_09.py` : TreeNode, BinaryTree, traversal DFS/BFS, rekonstruksi pohon
- `test_praktikum_09.py` : pengujian otomatis (unittest)

## Hasil Eksekusi

Perintah: `python praktikum_09.py`

```
=== Tugas 1: Properti Struktural ===
Tinggi pohon  : 2
Jumlah simpul : 6
Jumlah daun   : 3

=== Tugas 2: Traversal DFS ===
Pre-Order  : ['A', 'B', 'D', 'E', 'C', 'F']
In-Order   : ['D', 'B', 'E', 'A', 'C', 'F']
Post-Order : ['D', 'E', 'B', 'F', 'C', 'A']
Total ukuran direktori Root: 18000 KB

=== Tugas 3: BFS & Rekonstruksi ===
Level-Order: ['A', 'B', 'C', 'D', 'E', 'F']
Post-Order hasil rekonstruksi: ['D', 'E', 'B', 'F', 'C', 'A']
Sesuai ['D','E','B','F','C','A']? True
```

Perintah: `python -m unittest -v test_praktikum_09`

```
Ran 6 tests in 0.001s

OK
```

**Screenshot:**
 ![Hasil program](output.png)
 ![Hasil unittest](unittest.png)

## Studi Kasus: Ukuran Direktori (Post-Order)

Skripsi.pdf (2400) + Laporan.docx (600) + Video_Demo.mp4 (15000) = **18000 KB**.

## Jawaban Pertanyaan Analisis

### Analisis 1 - Kategori pohon

Pohon A-B-C-D-E-F termasuk **Binary Tree biasa** (bukan Full, Complete, Perfect, maupun Skewed):

- **Bukan Full:** simpul C hanya punya satu anak (F, tanpa anak kiri). Pohon Full mensyaratkan setiap simpul punya 0 atau 2 anak.
- **Bukan Complete:** pada level terakhir terdapat celah. Posisi anak kiri C kosong, padahal F (di sebelah kanannya) terisi. Pohon Complete harus terisi dari kiri tanpa celah.
- **Bukan Perfect:** tidak semua daun berada pada kedalaman yang sama, dan level terakhir tidak penuh (hanya 3 dari 4 posisi terisi, dengan 6 simpul dari 7 yang dibutuhkan).
- **Bukan Skewed:** simpul bercabang ke kiri dan kanan, bukan satu rantai lurus.

### Analisis 2 - Mengapa harus Post-Order

Ukuran sebuah folder bergantung pada ukuran seluruh isinya, sehingga ukuran anak-anaknya (subfolder dan berkas) harus sudah diketahui sebelum folder induk dihitung. Post-Order (LRN) memproses anak kiri dan kanan lebih dulu, baru simpul induk, sehingga urutan ini sesuai kebutuhan. Hal yang sama berlaku untuk penghapusan: sistem operasi tidak dapat menghapus direktori yang masih berisi, jadi isinya harus dihapus lebih dulu sebelum direktorinya. Dengan Pre-Order, induk diproses sebelum anaknya: total ukuran belum lengkap saat induk dihitung, dan direktori akan dihapus saat isinya masih ada, sehingga operasi gagal atau meninggalkan berkas yatim.

### Analisis 3 - Rekonstruksi dari Pre-Order dan Post-Order

**Tidak**, pohon tidak dapat direkonstruksi secara unik hanya dari Pre-Order dan Post-Order (kecuali pohonnya Full Binary Tree). Alasannya, jika sebuah simpul hanya punya satu anak, urutan tersebut tidak memberi tahu apakah anak itu berada di kiri atau kanan.

Contoh dua pohon berbeda dengan urutan yang sama:

```
Pohon 1:   A          Pohon 2:   A
          /                       \
         B                         B
```

- Pohon 1 (B anak kiri A): Pre-Order = `A, B`; Post-Order = `B, A`
- Pohon 2 (B anak kanan A): Pre-Order = `A, B`; Post-Order = `B, A`

Sebaliknya, Pre-Order + In-Order selalu menghasilkan pohon yang unik, karena posisi root di In-Order jelas memisahkan subtree kiri dan kanan.

## Unggah ke GitHub

```
git status
git add pertemuan-09/
git commit -m "docs & feat(pertemuan-09): complete BinaryTree lab, traversal, and unit tests"
git push origin main
```

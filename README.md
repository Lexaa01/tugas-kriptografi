# Sistem Deteksi Perubahan Data Profil User

## Deskripsi

Program ini dibuat dengan Python untuk mendeteksi apakah data profil user pernah berubah atau dimodifikasi. Data profil yang digunakan terdiri dari:

- Nama
- Email
- Nomor HP

Program menggunakan algoritma **MD5** dari library bawaan Python `hashlib` untuk membuat **checksum** dari data profil user. Jika data berubah, maka nilai hash MD5 juga akan berubah.

## Tujuan Program

Program ini membantu admin untuk mengetahui apakah data profil user masih sama atau sudah mengalami perubahan tanpa harus membandingkan setiap field secara manual.

## Fitur Program

Program ini sudah mencakup semua poin yang diminta:

- Menerima input data user awal
- Membuat hash MD5 dari data user awal
- Menyimpan hash awal ke dalam variabel
- Menerima input data user baru
- Membuat hash MD5 dari data user baru
- Membandingkan hash lama dan hash baru
- Menampilkan hash lama, hash baru, dan status perubahan data

## Teknologi yang Digunakan

- Python 3
- Library bawaan: `hashlib`

## Struktur File

- [main.py](d:/tugas/main.py) : program utama
- [README.md](d:/tugas/README.md) : penjelasan program

## Cara Menjalankan Program

1. Pastikan Python 3 sudah terpasang di komputer.
2. Buka terminal atau command prompt pada folder proyek.
3. Jalankan perintah berikut:

```bash
python main.py
```

## Alur Program

1. User memasukkan data awal: nama, email, dan nomor HP.
2. Program membuat hash MD5 dari data awal.
3. Hash awal disimpan sebagai data pembanding.
4. User memasukkan data baru: nama, email, dan nomor HP.
5. Program membuat hash MD5 dari data baru.
6. Program membandingkan hash lama dan hash baru.
7. Program menampilkan hasil apakah data berubah atau tidak.

## Contoh Hasil

Jika data lama dan data baru sama, maka:

- Hash MD5 Lama = Hash MD5 Baru
- Status = Data Tidak Berubah

Jika ada perubahan pada data baru, maka:

- Hash MD5 Lama != Hash MD5 Baru
- Status = Data Berubah

## Contoh Input

Data awal:

- Nama: Budi
- Email: budi@mail.com
- Nomor HP: 08123

Data baru:

- Nama: Budi
- Email: budi2@mail.com
- Nomor HP: 08123

Hasil:

- Hash MD5 Lama dan Hash MD5 Baru berbeda
- Status: Data Berubah

## Kesimpulan

Program ini berhasil mengimplementasikan deteksi perubahan data profil user menggunakan algoritma MD5 sesuai dengan kebutuhan tugas. Jika terdapat perbedaan sekecil apa pun pada data, maka hash MD5 yang dihasilkan juga akan berubah.

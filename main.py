import hashlib


def gabungkan_data(nama: str, email: str, no_hp: str) -> str:
    return f"{nama}|{email}|{no_hp}"


def buat_hash_md5(nama: str, email: str, no_hp: str) -> str:
    data = gabungkan_data(nama, email, no_hp)
    return hashlib.md5(data.encode("utf-8")).hexdigest()


def input_data_user(judul: str) -> tuple[str, str, str]:
    print(f"\n=== {judul} ===")
    nama = input("Masukkan Nama     : ")
    email = input("Masukkan Email    : ")
    no_hp = input("Masukkan Nomor HP : ")
    return nama, email, no_hp


def main() -> None:
    print("SISTEM DETEKSI PERUBAHAN DATA PROFIL USER")
    print("Program ini menggunakan MD5 untuk membuat checksum data profil user.")

    nama_awal, email_awal, no_hp_awal = input_data_user("INPUT DATA USER AWAL")
    hash_awal = buat_hash_md5(nama_awal, email_awal, no_hp_awal)

    print("\nHash awal berhasil disimpan.")

    nama_baru, email_baru, no_hp_baru = input_data_user("INPUT DATA USER BARU")
    hash_baru = buat_hash_md5(nama_baru, email_baru, no_hp_baru)

    status = "Data Tidak Berubah" if hash_awal == hash_baru else "Data Berubah"

    print("\n=== HASIL PERBANDINGAN ===")
    print(f"Hash MD5 Lama : {hash_awal}")
    print(f"Hash MD5 Baru : {hash_baru}")
    print(f"Status        : {status}")


if __name__ == "__main__":
    main()
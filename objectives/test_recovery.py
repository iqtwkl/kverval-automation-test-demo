# Recovery: sistem tetap merespons saat database gagal, lalu pulih
import sqlite3
from unittest.mock import Mock
from layanan import LayananNilai

def test_pulih_setelah_database_gagal():
    repo = Mock()
    repo.simpan.side_effect = [sqlite3.OperationalError("db mati"), None]
    layanan = LayananNilai(repo)

    assert layanan.proses("001", 80, 70, 90) == "Error: Gagal menyimpan"
    assert layanan.proses("001", 80, 70, 90) == "Lulus"

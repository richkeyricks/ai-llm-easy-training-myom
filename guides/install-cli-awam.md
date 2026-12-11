# Tutorial Install CLI untuk Orang Awam

CLI artinya satu baris perintah. Sesudah itu Richkeyrick AI Studio terbuka di browser kamu di localhost, seperti aplikasi biasa.

## Langkah 1, pasang uv sekali saja

Windows, buka PowerShell lalu tempel:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Tutup dan buka lagi PowerShell sesudah selesai.

## Langkah 2, jalankan Studio

```powershell
uvx risky-ai-studio
```

Perintah ini mengunduh Studio dan mesinnya sekali saja, lalu membuka `http://127.0.0.1:8765` di browser. Layar Analyzing membaca hardware kamu dan memilih model otomatis. Model bawaan Richkeyrick AI LLM ikut tertanam pada paket Full, atau diunduh sekali ber-hash pada paket Lite.

## Langkah berikutnya

Jalankan perintah yang sama setiap kali ingin memakai Studio. Tidak ada yang perlu diinstall ulang.

```powershell
uvx risky-ai-studio
```

## Pakai model kamu sendiri

Di Studio, buka Pustaka Model, pilih **Tambah model GGUF**, lalu arahkan ke berkas model di PC kamu. Simulator memberi vonis hijau kuning merah sebelum model dimuat.

## Masalah umum

- Perintah uvx tidak dikenal: tutup PowerShell, buka lagi, coba sekali lagi.
- Port 8765 dipakai: jalankan `uvx risky-ai-studio --port 8766`.
- Unduhan pertama lama: itu mesin dan model, berikutnya langsung jalan offline.

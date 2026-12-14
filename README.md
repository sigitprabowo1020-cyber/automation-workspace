# automation-workspace

Workspace terstruktur untuk tugas rutin yang dijalankan otomatis oleh GitHub Actions.

## Struktur

- `scripts/` - skrip untuk tugas otomatis
- `.github/workflows/` - jadwal dan konfigurasi proses otomatis
- `reports/` - hasil yang dibuat oleh workflow

## Jalankan lokal

```bash
python3 scripts/generate_status_report.py
```

Laporan dibuat di `reports/status.md`.

## Otomasi

Workflow dijalankan saat ada push ke `main`, melalui tombol **Run workflow**, dan setiap hari pukul 09:00 UTC.

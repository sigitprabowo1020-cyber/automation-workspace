from datetime import datetime, timezone
from pathlib import Path


def main() -> None:
    repo_root = Path(__file__).resolve().parent.parent
    reports_dir = repo_root / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    report = "\n".join(
        [
            "# Status Otomatis",
            "",
            f"Diperbarui: `{timestamp}`",
            "",
            "- Repository: terhubung",
            "- Struktur: tersusun",
            "- Workflow: aktif",
            "",
        ]
    )
    (reports_dir / "status.md").write_text(report, encoding="utf-8")


if __name__ == "__main__":
    main()

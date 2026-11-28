import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import requests


# ==========================================
# 1. PENGATURAN FOLDER DAN API
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

RAW_FOLDER = PROJECT_ROOT / "data" / "raw" / "world_bank_wdi"

RAW_FOLDER.mkdir(parents=True, exist_ok=True)

API_URL = "https://api.worldbank.org/v2/country"

SNAPSHOT_PATH = RAW_FOLDER / "country_metadata_snapshot.json"
MANIFEST_PATH = RAW_FOLDER / "country_metadata_manifest.json"
CHECKSUM_PATH = RAW_FOLDER / "country_metadata.sha256"


# ==========================================
# 2. MENGAMBIL METADATA WORLD BANK
# ==========================================

def main():

    print("====================================")
    print("WORLD BANK COUNTRY METADATA")
    print("====================================")

    print("\nMengambil metadata dari World Bank API...")

    response = requests.get(
        API_URL,
        params={
            "format": "json",
            "per_page": 1000
        },
        timeout=60
    )

    response.raise_for_status()

    data = response.json()

    if not isinstance(data, list) or len(data) < 2:
        raise ValueError("Format respons API tidak sesuai.")

    api_info = data[0]
    records = data[1] or []

    if len(records) != api_info["total"]:
        raise ValueError(
            "Jumlah data yang diterima tidak sesuai "
            "dengan total metadata API."
        )

    # ======================================
    # 3. MEMERIKSA DAN MENYIMPAN METADATA
    # ======================================

    required_fields = ["id", "name", "region"]

    for record in records:

        for field in required_fields:

            if field not in record:
                raise ValueError(
                    f"Field {field} tidak ditemukan."
                )

    snapshot = {
        "source": "World Bank Country API",
        "api_url": API_URL,
        "retrieved_at": datetime.now(
            timezone.utc
        ).isoformat(),
        "total_records": len(records),
        "countries": records
    }

    snapshot_text = json.dumps(
        snapshot,
        ensure_ascii=False,
        indent=2
    )

    SNAPSHOT_PATH.write_text(
        snapshot_text,
        encoding="utf-8"
    )

    # ======================================
    # 4. MEMBUAT CHECKSUM SHA256
    # ======================================

    checksum = hashlib.sha256(
        SNAPSHOT_PATH.read_bytes()
    ).hexdigest()

    CHECKSUM_PATH.write_text(
        f"{checksum}  {SNAPSHOT_PATH.name}\n",
        encoding="utf-8"
    )

    # ======================================
    # 5. MEMBUAT MANIFEST
    # ======================================

    aggregate_count = sum(
        1
        for record in records
        if record["region"]["id"] == "NA"
    )

    manifest = {
        "source": "World Bank Country API",
        "api_url": API_URL,
        "retrieved_at": snapshot["retrieved_at"],
        "total_records": len(records),
        "aggregate_entities": aggregate_count,
        "individual_entities": len(records) - aggregate_count,
        "snapshot_file": SNAPSHOT_PATH.name,
        "sha256": checksum
    }

    MANIFEST_PATH.write_text(
        json.dumps(
            manifest,
            ensure_ascii=False,
            indent=2
        ),
        encoding="utf-8"
    )

    # ======================================
    # 6. MENAMPILKAN HASIL
    # ======================================

    print("\nMETADATA BERHASIL DISIMPAN")

    print(f"Total entitas       : {len(records)}")
    print(f"Entitas agregat     : {aggregate_count}")
    print(
        f"Entitas non-agregat : "
        f"{len(records) - aggregate_count}"
    )

    print("\nFile yang dibuat:")
    print(SNAPSHOT_PATH)
    print(MANIFEST_PATH)
    print(CHECKSUM_PATH)

    print("\nSHA256:")
    print(checksum)


if __name__ == "__main__":
    main()

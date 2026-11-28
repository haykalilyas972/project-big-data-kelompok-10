import json
import pandas as pd

from pathlib import Path


# ==========================================
# 1. PENGATURAN FOLDER
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

RAW_FOLDER = PROJECT_ROOT / "data" / "raw" / "world_bank_wdi"
PROCESSED_FOLDER = PROJECT_ROOT / "data" / "processed"

METADATA_PATH = RAW_FOLDER / "country_metadata_snapshot.json"

PROCESSED_FOLDER.mkdir(parents=True, exist_ok=True)


# ==========================================
# 2. DAFTAR INDIKATOR
# ==========================================

INDICATORS = {
    "GDP_Growth": "NY.GDP.MKTP.KD.ZG",
    "GDP_per_Capita": "NY.GDP.PCAP.CD",
    "Unemployment": "SL.UEM.TOTL.ZS",
    "Internet_Users": "IT.NET.USER.ZS",
    "Population": "SP.POP.TOTL",
    "FDI": "BX.KLT.DINV.WD.GD.ZS"
}


# ==========================================
# 3. MEMBACA METADATA WORLD BANK
# ==========================================

def load_country_metadata():

    print("Membaca metadata negara World Bank...")

    if not METADATA_PATH.exists():
        raise FileNotFoundError(
            f"Snapshot metadata tidak ditemukan: {METADATA_PATH}"
        )

    with open(METADATA_PATH, "r", encoding="utf-8") as file:
        metadata = json.load(file)

    countries = metadata.get("countries")

    if not isinstance(countries, list) or not countries:
        raise ValueError(
            "Data countries dalam snapshot metadata kosong atau tidak valid."
        )

    metadata_map = {}

    for item in countries:

        code = item.get("id")
        region = item.get("region")

        if not code or not isinstance(region, dict):
            raise ValueError(
                "Struktur metadata negara tidak lengkap."
            )

        if code in metadata_map:
            raise ValueError(
                f"Kode metadata duplikat: {code}"
            )

        metadata_map[code] = {
            "country": item.get("name"),
            "region_id": region.get("id"),
            "region_name": region.get("value")
        }

    aggregate_count = sum(
        1
        for item in metadata_map.values()
        if item["region_id"] == "NA"
    )

    print(f"Total metadata: {len(metadata_map)}")
    print(f"Entitas agregat metadata: {aggregate_count}")

    return metadata_map


# ==========================================
# 4. MEMBACA DATA JSON
# ==========================================

def load_indicator(indicator_name, indicator_code):

    print(f"\nMembaca data: {indicator_name}")

    file_pattern = f"{indicator_code}_page_*.json"
    files = sorted(RAW_FOLDER.glob(file_pattern))

    if not files:
        raise FileNotFoundError(
            f"File tidak ditemukan: {file_pattern}"
        )

    records = []

    for file_path in files:

        with open(file_path, "r", encoding="utf-8") as file:
            content = json.load(file)

        if not isinstance(content, list) or len(content) < 2:
            raise ValueError(
                f"Format JSON tidak sesuai: {file_path.name}"
            )

        records.extend(content[1] or [])

    df = pd.DataFrame(records)

    if df.empty:
        raise ValueError(
            f"Tidak ada data untuk {indicator_name}"
        )

    df["country"] = df["country"].apply(
        lambda x: x.get("value")
        if isinstance(x, dict)
        else x
    )

    df["countryiso3code"] = (
        df["countryiso3code"]
        .astype("string")
        .str.strip()
        .str.upper()
    )

    df["value"] = pd.to_numeric(
        df["value"],
        errors="coerce"
    )

    df["date"] = pd.to_numeric(
        df["date"],
        errors="coerce"
    )

    df["indicator_name"] = indicator_name

    return df


# ==========================================
# 5. KLASIFIKASI ENTITAS
# ==========================================

def classify_entities(df, metadata_map):

    df = df.copy()

    classifications = []

    entity_types = []
    region_ids = []
    region_names = []
    exclusion_reasons = []

    for _, row in df.iterrows():

        code = row["countryiso3code"]
        country = row["country"]

        if pd.isna(code) or not code:

            entity_type = "invalid_iso3"
            region_id = None
            region_name = None
            reason = "Kode ISO3 kosong"

        elif not pd.Series([code]).str.fullmatch(
            r"[A-Z]{3}",
            na=False
        ).iloc[0]:

            entity_type = "invalid_iso3"
            region_id = None
            region_name = None
            reason = "Format kode ISO3 tidak valid"

        elif code not in metadata_map:

            entity_type = "unmatched_metadata"
            region_id = None
            region_name = None
            reason = "Kode tidak ditemukan dalam metadata World Bank"

        else:

            metadata = metadata_map[code]

            region_id = metadata["region_id"]
            region_name = metadata["region_name"]

            if region_id == "NA":

                entity_type = "aggregate"
                reason = "Region World Bank diklasifikasikan sebagai Aggregates"

            else:

                entity_type = "individual_entity"
                reason = ""

        entity_types.append(entity_type)
        region_ids.append(region_id)
        region_names.append(region_name)
        exclusion_reasons.append(reason)

        classifications.append({
            "country": country,
            "countryiso3code": code,
            "entity_type": entity_type,
            "region_id": region_id,
            "region_name": region_name,
            "exclusion_reason": reason
        })

    df["entity_type"] = entity_types
    df["region_id"] = region_ids
    df["region_name"] = region_names
    df["exclusion_reason"] = exclusion_reasons

    classification_df = pd.DataFrame(classifications)

    return df, classification_df


# ==========================================
# 6. PROSES CLEANING DAN INTEGRATION
# ==========================================

def main():

    print("====================================")
    print("WORLD BANK WDI DATA CLEANING")
    print("====================================")

    metadata_map = load_country_metadata()

    datasets = []
    excluded_aggregates = []
    classification_records = []
    cleaning_summary = []

    for name, code in INDICATORS.items():

        df = load_indicator(name, code)

        total_before = len(df)

        df, classification_df = classify_entities(
            df,
            metadata_map
        )

        classification_records.append(classification_df)

        # Memisahkan entitas berdasarkan klasifikasi metadata

        country_df = df[
            df["entity_type"] == "individual_entity"
        ].copy()

        aggregate_df = df[
            df["entity_type"] == "aggregate"
        ].copy()

        invalid_df = df[
            df["entity_type"].isin([
                "invalid_iso3",
                "unmatched_metadata"
            ])
        ].copy()

        # Mengumpulkan data agregat yang dikeluarkan

        if not aggregate_df.empty:

            excluded_aggregates.append(
                aggregate_df[
                    [
                        "country",
                        "countryiso3code",
                        "date",
                        "value",
                        "indicator_name"
                    ]
                ]
            )

        # Memeriksa duplikasi data individual

        duplicate_count = country_df.duplicated(
            subset=["countryiso3code", "date"]
        ).sum()

        if duplicate_count > 0:
            raise ValueError(
                f"Ditemukan {duplicate_count} duplikasi "
                f"pada indikator {name}."
            )

        # Menyiapkan data indikator

        country_df = country_df[
            [
                "country",
                "countryiso3code",
                "date",
                "value"
            ]
        ].copy()

        country_df = country_df.rename(
            columns={"value": name}
        )

        datasets.append(country_df)

        cleaning_summary.append({

            "indicator": name,
            "records_before": total_before,
            "individual_entity_records": len(country_df),
            "excluded_aggregate_records": len(aggregate_df),
            "excluded_invalid_iso3_records": len(invalid_df),
            "duplicate_records": int(duplicate_count)

        })

        print(
            f"{name}: "
            f"{len(country_df)} entitas individual, "
            f"{len(aggregate_df)} agregat, "
            f"{len(invalid_df)} kode tidak valid/tidak cocok."
        )

    # ======================================
    # 7. MEMBANGUN DAFTAR NEGARA DAN TAHUN
    # ======================================

    print("\nMenggabungkan data entitas dan tahun...")

    key_datasets = []

    for df in datasets:

        key_datasets.append(
            df[
                [
                    "country",
                    "countryiso3code",
                    "date"
                ]
            ]
        )

    master_data = pd.concat(
        key_datasets,
        ignore_index=True
    )

    master_data = master_data.drop_duplicates(
        subset=["countryiso3code", "date"]
    )

    # ======================================
    # 8. MENGGABUNGKAN ENAM INDIKATOR
    # ======================================

    print("Mengintegrasikan enam indikator...")

    for df in datasets:

        indicator_column = [
            col for col in df.columns
            if col not in [
                "country",
                "countryiso3code",
                "date"
            ]
        ][0]

        master_data = master_data.merge(
            df[
                [
                    "countryiso3code",
                    "date",
                    indicator_column
                ]
            ],
            on=["countryiso3code", "date"],
            how="left",
            validate="one_to_one"
        )

    master_data = master_data.sort_values(
        by=["country", "date"]
    ).reset_index(drop=True)

    final_columns = [
        "country",
        "countryiso3code",
        "date",
        "GDP_Growth",
        "GDP_per_Capita",
        "Unemployment",
        "Internet_Users",
        "Population",
        "FDI"
    ]

    master_data = master_data[final_columns]

    # ======================================
    # 9. MENYIMPAN DATA HASIL CLEANING
    # ======================================

    master_data.to_csv(
        PROCESSED_FOLDER / "wdi_cleaned.csv",
        index=False
    )

    print("\nData hasil cleaning berhasil disimpan.")

    # ======================================
    # 10. MEMERIKSA MISSING VALUES
    # ======================================

    print("Memeriksa missing values...")

    missing_summary = []

    for indicator in INDICATORS:

        missing_count = master_data[indicator].isna().sum()
        total_count = len(master_data)

        missing_summary.append({

            "indicator": indicator,
            "total_records": total_count,
            "missing_values": int(missing_count),
            "valid_values": int(total_count - missing_count),
            "missing_percentage": round(
                (missing_count / total_count) * 100, 2
            ) if total_count else 0

        })

    missing_df = pd.DataFrame(missing_summary)

    missing_df.to_csv(
        PROCESSED_FOLDER / "missing_values_after_cleaning.csv",
        index=False
    )

    # ======================================
    # 11. MEMBUAT DATASET LENGKAP
    # ======================================

    print("Membuat dataset dengan data lengkap...")

    indicator_columns = list(INDICATORS.keys())

    complete_data = master_data.dropna(
        subset=indicator_columns
    ).copy()

    complete_data.to_csv(
        PROCESSED_FOLDER / "wdi_complete.csv",
        index=False
    )

    # ======================================
    # 12. MENYIMPAN DATA AGREGAT
    # ======================================

    if excluded_aggregates:

        excluded_df = pd.concat(
            excluded_aggregates,
            ignore_index=True
        )

    else:

        excluded_df = pd.DataFrame(
            columns=[
                "country",
                "countryiso3code",
                "date",
                "value",
                "indicator_name"
            ]
        )

    excluded_df.to_csv(
        PROCESSED_FOLDER / "excluded_aggregates.csv",
        index=False
    )

    # ======================================
    # 13. MENYIMPAN KLASIFIKASI ENTITAS
    # ======================================

    classification_df = pd.concat(
        classification_records,
        ignore_index=True
    )

    classification_df = classification_df.drop_duplicates(
        subset=["country", "countryiso3code"]
    )

    classification_df = classification_df.sort_values(
        by=["entity_type", "country"]
    ).reset_index(drop=True)

    classification_df.to_csv(
        PROCESSED_FOLDER / "entity_classification.csv",
        index=False
    )

    # ======================================
    # 14. MENYIMPAN RINGKASAN CLEANING
    # ======================================

    summary_df = pd.DataFrame(cleaning_summary)

    summary_df.to_csv(
        PROCESSED_FOLDER / "cleaning_summary.csv",
        index=False
    )

    # ======================================
    # 15. MENAMPILKAN HASIL
    # ======================================

    print("\n====================================")
    print("HASIL DATA CLEANING")
    print("====================================")

    print(f"Total baris setelah cleaning: {len(master_data)}")
    print(f"Total baris data lengkap: {len(complete_data)}")
    print(f"Total agregat dikeluarkan: {len(excluded_df)}")

    print("\nKLASIFIKASI ENTITAS:")

    print(
        classification_df["entity_type"]
        .value_counts(dropna=False)
        .to_string()
    )

    print("\nRINGKASAN MISSING VALUES:")
    print(missing_df.to_string(index=False))

    print("\nRINGKASAN CLEANING:")
    print(summary_df.to_string(index=False))

    print("\n====================================")
    print("DATA CLEANING BERHASIL")
    print("====================================")

    print(f"Lokasi hasil: {PROCESSED_FOLDER}")


# ==========================================
# 16. MENJALANKAN PROGRAM
# ==========================================

if __name__ == "__main__":
    main()

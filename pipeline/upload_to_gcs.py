from pathlib import Path

from google.cloud import storage

from ingestion.config import GCP_PROJECT_ID, GCS_BUCKET

LOCAL_PATHS = [
    Path("data/raw"),
    Path("data/reference"),
    Path("data/processed"),
]


def upload_directory(bucket_name: str, source_dir: Path, prefix: str) -> None:
    client = storage.Client(project=GCP_PROJECT_ID)
    bucket = client.bucket(bucket_name)

    for path in source_dir.rglob("*"):
        if path.is_file():
            relative_path = path.relative_to(source_dir)
            blob_name = f"{prefix}/{relative_path.as_posix()}"
            blob = bucket.blob(blob_name)
            if blob.exists():
                print(f"Skipping existing blob: gs://{bucket_name}/{blob_name}")
            else:
                blob.upload_from_filename(path)
                print(f"Uploaded {path} -> gs://{bucket_name}/{blob_name}")


def main() -> None:
    for local_path in LOCAL_PATHS:
        if not local_path.exists():
            print(f"Skipping missing path: {local_path}")
            continue

        upload_directory(
            bucket_name=GCS_BUCKET,
            source_dir=local_path,
            prefix=local_path.name,
        )


if __name__ == "__main__":
    main()
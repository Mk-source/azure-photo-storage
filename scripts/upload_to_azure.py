import os
import sys
from pathlib import Path
from azure.storage.blob import BlobServiceClient, ContentSettings

# Konfiguracja
CONNECTION_STRING = os.environ.get("AZURE_STORAGE_CONNECTION_STRING", "")
CONTAINER_NAME = os.environ.get("AZURE_CONTAINER_NAME", "photos")

SUPPORTED_FORMATS = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".heif", ".cr2", ".nef", ".arw"}
CONTENT_TYPE_MAP = {
      ".jpg": "image/jpeg",
      ".jpeg": "image/jpeg",
      ".png": "image/png",
      ".webp": "image/webp",
      ".heic": "image/heic",
      ".heif": "image/heif",
}


def get_blob_service_client() -> BlobServiceClient:
      if not CONNECTION_STRING:
                raise ValueError("AZURE_STORAGE_CONNECTION_STRING not set")
            return BlobServiceClient.from_connection_string(CONNECTION_STRING)


def upload_photo(file_path: str, subfolder: str = "originals") -> str:
      path = Path(file_path)
    if path.suffix.lower() not in SUPPORTED_FORMATS:
              raise ValueError(f"Unsupported format: {path.suffix}")

    blob_name = f"{subfolder}/{path.name}"
    content_type = CONTENT_TYPE_MAP.get(path.suffix.lower(), "application/octet-stream")

    client = get_blob_service_client()
    container_client = client.get_container_client(CONTAINER_NAME)

    with open(file_path, "rb") as data:
              container_client.upload_blob(
                            name=blob_name,
                            data=data,
                            overwrite=True,
                            content_settings=ContentSettings(content_type=content_type),
              )

    blob_url = f"https://{client.account_name}.blob.core.windows.net/{CONTAINER_NAME}/{blob_name}"
    print(f"Uploaded: {path.name} -> {blob_url}")
    return blob_url


def upload_folder(folder_path: str, subfolder: str = "originals") -> list:
      uploaded = []
    folder = Path(folder_path)
    for file in folder.iterdir():
              if file.is_file() and file.suffix.lower() in SUPPORTED_FORMATS:
                            try:
                                              url = upload_photo(str(file), subfolder=subfolder)
                                              uploaded.append(url)
except Exception as e:
                print(f"Error uploading {file.name}: {e}", file=sys.stderr)
    return uploaded


if __name__ == "__main__":
      if len(sys.argv) < 2:
                print("Usage: python upload_to_azure.py <file_or_folder> [subfolder]")
                sys.exit(1)

    path_arg = sys.argv[1]
    subfolder_arg = sys.argv[2] if len(sys.argv) > 2 else "originals"

    target = Path(path_arg)
    if target.is_dir():
              results = upload_folder(path_arg, subfolder=subfolder_arg)
              print(f"\nUploaded {len(results)} files.")
elif target.is_file():
        upload_photo(path_arg, subfolder=subfolder_arg)
else:
        print(f"Path not found: {path_arg}", file=sys.stderr)
          sys.exit(1)

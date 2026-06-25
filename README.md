# azure-photo-storage

Podstawowe repozytorium do przechowywania zdjęć z integracją Microsoft Azure Blob Storage.

## Struktura repozytorium

```
azure-photo-storage/
├── photos/
│   ├── originals/       # Oryginalne zdjęcia
│   ├── thumbnails/      # Miniatury zdjęć
│   └── processed/       # Przetworzone zdjęcia
├── scripts/
│   └── upload_to_azure.py   # Skrypt do przesyłania na Azure
├── .gitignore
└── README.md
```

## Podłączenie do Microsoft Azure Blob Storage

### 1. Wymagania wstępne

- Konto Microsoft Azure ([portal.azure.com](https://portal.azure.com))
- - Zainstalowany Azure CLI lub pakiet Python `azure-storage-blob`
 
  - ### 2. Tworzenie zasobów w Azure
 
  - 1. Zaloguj się do [Azure Portal](https://portal.azure.com)
    2. 2. Utwórz **Resource Group**: `rg-photo-storage`
       3. 3. Utwórz **Storage Account** (np. `photostorageaccount`)
          4.    - Performance: Standard
                -    - Redundancy: LRS (Locally Redundant Storage)
                     - 4. W Storage Account utwórz **Blob Container** (np. `photos`)
                       5.    - Access level: Private
                         
                             - ### 3. Konfiguracja połączenia
                         
                             - Pobierz **Connection String** z Azure Portal:
                             - > Storage Account → Access keys → Connection string
                               >
                               > Ustaw zmienną środowiskową:
                               > ```bash
                               > export AZURE_STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=...;AccountKey=...;EndpointSuffix=core.windows.net"
                               > ```
                               >
                               > ### 4. Instalacja zależności
                               >
                               > ```bash
                               > pip install azure-storage-blob
                               > ```
                               >
                               > ### 5. Przykładowy skrypt przesyłania (Python)
                               >
                               > ```python
                               > from azure.storage.blob import BlobServiceClient
                               > import os
                               >
                               > connection_string = os.environ["AZURE_STORAGE_CONNECTION_STRING"]
                               > container_name = "photos"
                               >
                               > blob_service_client = BlobServiceClient.from_connection_string(connection_string)
                               > container_client = blob_service_client.get_container_client(container_name)
                               >
                               > def upload_photo(file_path: str):
                               >     blob_name = os.path.basename(file_path)
                               >     with open(file_path, "rb") as data:
                               >         container_client.upload_blob(name=blob_name, data=data, overwrite=True)
                               >     print(f"Uploaded: {blob_name}")
                               >
                               > # Przykład użycia
                               > upload_photo("photos/originals/moje_zdjecie.jpg")
                               > ```
                               >
                               > ### 6. Integracja z GitHub Actions (opcjonalnie)
                               >
                               > Dodaj sekret `AZURE_STORAGE_CONNECTION_STRING` w ustawieniach repozytorium:
                               > > Settings → Secrets and variables → Actions → New repository secret
                               > >
                               > > ## Obsługiwane formaty zdjęć
                               > >
                               > > - JPEG / JPG
                               > > - - PNG
                               > >   - - WEBP
                               > >     - - HEIC / HEIF
                               > >       - - RAW (CR2, NEF, ARW)
                               > >        
                               > >         - ## Licencja
                               > >        
                               > >         - MIT

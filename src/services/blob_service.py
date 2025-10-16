from azure.storage.blob import BlobServiceClient
from config import AZURE_STORAGE_CONNECTION_STRING, AZURE_STORAGE_CONTAINER

def upload_image_to_blob(image_file, filename):
    blob_service_client = BlobServiceClient.from_connection_string(AZURE_STORAGE_CONNECTION_STRING)
    container_client = blob_service_client.get_container_client(AZURE_STORAGE_CONTAINER)
    blob_client = container_client.get_blob_client(filename)
    blob_client.upload_blob(image_file, overwrite=True)
    return blob_client.url

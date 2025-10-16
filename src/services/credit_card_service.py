from azure.ai.formrecognizer import DocumentAnalysisClient
from azure.core.credentials import AzureKeyCredential
from config import AZURE_FORM_RECOGNIZER_ENDPOINT, AZURE_FORM_RECOGNIZER_KEY

def analyze_credit_card(image_url):
    client = DocumentAnalysisClient(
        endpoint=AZURE_FORM_RECOGNIZER_ENDPOINT,
        credential=AzureKeyCredential(AZURE_FORM_RECOGNIZER_KEY)
    )

    poller = client.begin_analyze_document_from_url("prebuilt-idDocument", image_url)
    result = poller.result()

    info = {}
    for doc in result.documents:
        info['Nome do Titular'] = doc.fields.get("Name") and doc.fields["Name"].value
        info['Banco Emissor'] = "Bank Name"  # Mockado ou extraído
        info['Data de Validade'] = doc.fields.get("DateOfExpiration") and str(doc.fields["DateOfExpiration"].value)

    return info

import json

def check_unencrypted_storage_accounts():
    """Simule la vérification des comptes de stockage Azure qui n'ont pas le chiffrement activé."""
    return [
        {
            "resource_id": "/subscriptions/.../storageAccounts/unsecurestorage",
            "finding": "Le chiffrement pour les services de fichiers n'est pas activé sur le compte de stockage.",
            "status": "FAIL",
            "recommendation": "Activez le chiffrement pour tous les services dans les paramètres du compte de stockage."
        }
    ]

if __name__ == "__main__":
    azure_findings = check_unencrypted_storage_accounts()
    print(json.dumps(azure_findings, indent=2))

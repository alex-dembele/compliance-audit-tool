import json

def check_public_gcs_buckets():
    """Simule un scan des buckets Google Cloud Storage ouverts au public."""
    return [
         {
            "resource_id": "gcs://my-public-bucket",
            "finding": "Le bucket Google Cloud Storage est publiquement accessible à 'allUsers'.",
            "status": "FAIL",
            "recommendation": "Supprimez 'allUsers' et 'allAuthenticatedUsers' des politiques IAM du bucket."
        }
    ]

if __name__ == "__main__":
    gcp_findings = check_public_gcs_buckets()
    print(json.dumps(gcp_findings, indent=2))

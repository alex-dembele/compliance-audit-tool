import boto3
import json

def check_public_s3_buckets():
    """Scanne tous les buckets S3 pour identifier ceux qui sont accessibles publiquement."""
    findings = []
    s3 = boto3.client('s3')
    try:
        response = s3.list_buckets()
        for bucket in response['Buckets']:
            bucket_name = bucket['Name']
            try:
                pbas = s3.get_public_access_block(Bucket=bucket_name)
                if not all(pbas['PublicAccessBlockConfiguration'].values()):
                     findings.append({
                        "resource_id": bucket_name,
                        "finding": "Le bucket S3 a des paramètres d'accès public partiellement désactivés.",
                        "status": "FAIL",
                        "recommendation": "Activez 'Block all public access' pour ce bucket."
                    })
            except s3.exceptions.ClientError:
                findings.append({
                    "resource_id": bucket_name,
                    "finding": "Impossible de vérifier les paramètres 'Public Access Block'.",
                    "status": "FAIL",
                    "recommendation": "Vérifiez manuellement les ACLs et activez 'Block all public access'."
                })
    except Exception as e:
        print(f"Erreur lors de l'audit S3: {e}")
    return findings

if __name__ == "__main__":
    aws_findings = check_public_s3_buckets()
    print(json.dumps(aws_findings, indent=2))

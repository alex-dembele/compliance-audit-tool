# Outil d'Audit de Conformité Automatisé pour Environnements Multi-Cloud

## 1. Vue d'ensemble du Projet

Ce projet fournit un outil automatisé pour auditer la conformité des environnements cloud sur AWS, Azure et GCP par rapport à des normes de l'industrie comme l'ISO 27001, le RGPD et SOC 2. Il résout le problème des audits manuels, qui sont lents, coûteux et sujets aux erreurs, en fournissant des scans réguliers et des rapports exploitables.

L'objectif principal est de permettre aux entreprises de maintenir en continu une posture de conformité solide, de réduire les risques de pénalités et de libérer les équipes de sécurité pour qu'elles se concentrent sur des tâches à plus forte valeur ajoutée.

## 2. Fonctionnalités Clés

- **Scans Multi-Cloud :** Scripts d'audit dédiés pour AWS, Azure et Google Cloud Platform.
- **Tableau de Bord de Conformité :** Une application web Flask, conteneurisée et déployée sur Kubernetes, pour visualiser l'état de la conformité en temps réel.
- **Rapports Automatisés :** Génération de rapports de conformité au format PDF.
- **Provisionnement en tant que Code (IaC) :** Utilisation de Terraform pour déployer les ressources nécessaires à l'audit (ex: règles AWS Config, attributions Azure Policy).
- **Surveillance Continue :** Intégration avec Prometheus et Grafana pour surveiller la fréquence des audits et les dérives de conformité.
- **CI/CD et Alertes :** Un pipeline GitHub Actions pour automatiser les scans, la génération de rapports et l'envoi de notifications Slack pour les violations critiques.
- **Cartographie de la Conformité :** Mise en correspondance des résultats techniques avec des contrôles spécifiques (ex: contrôles ISO 27001 A.9.4 sur le contrôle d'accès).

## 3. Architecture Technique (Tech Stack)

- **Backend & Scripting :** Python, Flask
- **Fournisseurs Cloud :** AWS (Boto3), Azure (Azure SDK for Python), GCP (Google Cloud Client Libraries)
- **Infrastructure as Code :** Terraform
- **Conteneurisation & Orchestration :** Docker, Kubernetes, Helm
- **CI/CD :** GitHub Actions
- **Surveillance :** Prometheus, Grafana
- **Notifications :** Slack

## 4. Structure du Répertoire

\`\`\`
compliance-audit-tool/
├── app/
│   ├── main.py
│   ├── templates/
│   │   └── index.html
│   └── static/
│       └── css/
│           └── style.css
├── scripts/
│   ├── aws-audit.py
│   ├── azure-audit.py
│   └── gcp-audit.py
├── kubernetes/
│   ├── flask-deployment.yaml
│   └── helm/
│       └── compliance-tool/
├── monitoring/
│   ├── prometheus.yml
│   └── grafana-dashboards/
│       └── compliance-dashboard.json
├── .github/workflows/
│   └── compliance-scan.yml
└── README.md
\`\`\`

## 5. Guide d'Installation et de Déploiement

### Prérequis

- Comptes AWS, Azure et GCP avec les permissions appropriées.
- Terraform CLI installé.
- kubectl et Helm installés.
- Docker Desktop ou un cluster Kubernetes accessible.
- Identifiants d'API pour les clouds stockés en tant que secrets GitHub (\`AWS_ACCESS_KEY_ID\`, \`AZURE_CREDENTIALS\`, \`GCP_CREDENTIALS\`).

### Étapes

1.  **Provisionner l'Infrastructure d'Audit :**
    \`\`\`bash
    cd terraform/
    terraform init
    terraform apply
    \`\`\`

2.  **Construire et Pousser l'Image Docker :**
    \`\`\`bash
    docker build -t votre-registre/compliance-audit-tool:latest .
    docker push votre-registre/compliance-audit-tool:latest
    \`\`\`

3.  **Déployer sur Kubernetes :**
    \`\`\`bash
    kubectl apply -f kubernetes/flask-deployment.yaml
    \`\`\`

## 6. Cartographie de la Conformité (Exemple)

| Contrôle ISO 27001 | Description du Contrôle                       | Vérification Technique Automatisée                             |
| :----------------- | :-------------------------------------------- | :------------------------------------------------------------- |
| **A.9.4.1** | Limitation de l'accès à l'information         | Scan des buckets S3 publics, des bases de données ouvertes.     |
| **A.9.1.2** | Accès aux réseaux et services réseau          | Audit des groupes de sécurité avec des règles trop permissives. |

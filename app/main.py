from flask import Flask, render_template
import json
import subprocess

app = Flask(__name__)

def run_script(script_path):
    """Exécute un script et retourne sa sortie JSON."""
    try:
        # Note: L'utilisation de shell=True n'est pas recommandée en production sans validation des entrées.
        result = subprocess.run(['python', script_path], capture_output=True, text=True, check=True)
        return json.loads(result.stdout)
    except (subprocess.CalledProcessError, FileNotFoundError, json.JSONDecodeError) as e:
        print(f"Erreur en exécutant {script_path}: {e}")
        return [{"error": str(e), "status": "ERROR"}]

@app.route('/')
def dashboard():
    all_findings = {
        "aws": run_script('scripts/aws-audit.py'),
        "azure": run_script('scripts/azure-audit.py'),
        "gcp": run_script('scripts/gcp-audit.py')
    }
    
    stats = {
        "aws_fails": len([f for f in all_findings["aws"] if f.get("status") == "FAIL"]),
        "azure_fails": len([f for f in all_findings["azure"] if f.get("status") == "FAIL"]),
        "gcp_fails": len([f for f in all_findings["gcp"] if f.get("status") == "FAIL"]),
    }
    
    return render_template('index.html', findings=all_findings, stats=stats)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

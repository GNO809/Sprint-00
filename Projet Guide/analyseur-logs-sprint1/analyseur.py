import os
import sys
import datetime
import argparse
import csv
from collections import Counter
try:
    import matplotlib.pyplot as plt
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False
    print("Attention: Matplotlib non installé. Pas de graphiques.")

# Configuration par défaut
DEFAULT_LOG_FILE = "logs/exemple.log"
REPORT_DIR = "rapports"

def parse_arguments():
    parser = argparse.ArgumentParser(description="Analyseur de logs avancé")
    parser.add_argument("log_files", nargs="*", default=[DEFAULT_LOG_FILE], help="Chemin vers le(s) fichier(s) de logs")
    parser.add_argument("--csv", action="store_true", help="Générer un fichier CSV des statistiques")
    parser.add_argument("--graph", action="store_true", help="Générer un graphique des erreurs")
    return parser.parse_args()

def analyze_file(log_path):
    if not os.path.exists(log_path):
        print(f"Erreur : Le fichier {log_path} n'existe pas.")
        return None

    stats = {
        "total_lines": 0,
        "levels": Counter(),
        "errors_by_hour": Counter(),
        "errors": []
    }

    try:
        with open(log_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                
                stats["total_lines"] += 1
                parts = line.split()
                
                # Format: DATE TIME LEVEL MESSAGE
                if len(parts) >= 3:
                    # Extraction date/heure (YYYY-MM-DD HH:MM:SS)
                    date_str = parts[0]
                    time_str = parts[1]
                    level = parts[2]
                    
                    stats["levels"][level] += 1
                    
                    if level == "ERROR":
                        stats["errors"].append(line)
                        # Extraction de l'heure (HH)
                        hour = time_str.split(':')[0]
                        stats["errors_by_hour"][f"{date_str} {hour}h"] += 1
                        
    except Exception as e:
        print(f"Erreur lecture {log_path}: {e}")
        return None
        
    return stats

def generate_graph(stats, output_path):
    if not MATPLOTLIB_AVAILABLE:
        print("Graphique impossible : Matplotlib manquant.")
        return

    hours = sorted(stats["errors_by_hour"].keys())
    counts = [stats["errors_by_hour"][h] for h in hours]
    
    if not hours:
        print("Pas assez de données pour le graphique.")
        return

    plt.figure(figsize=(10, 6))
    plt.bar(hours, counts, color='red')
    plt.xlabel('Heure')
    plt.ylabel("Nombre d'erreurs")
    plt.title("Distribution des erreurs par heure")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    print(f"Graphique généré : {output_path}")

def main():
    args = parse_arguments()
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    
    # Agrégation des stats si plusieurs fichiers
    global_stats = {
        "total_lines": 0,
        "levels": Counter(),
        "errors_by_hour": Counter(),
        "errors": []
    }
    
    for log_file in args.log_files:
        print(f"Analyse de {log_file}...")
        file_stats = analyze_file(log_file)
        if file_stats:
            global_stats["total_lines"] += file_stats["total_lines"]
            global_stats["levels"].update(file_stats["levels"])
            global_stats["errors_by_hour"].update(file_stats["errors_by_hour"])
            global_stats["errors"].extend(file_stats["errors"])

    # Génération du rapport texte
    report_path = f"{REPORT_DIR}/rapport_{timestamp}.txt"
    os.makedirs(REPORT_DIR, exist_ok=True)
    
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("╔═══════════════════════════════════════╗\n")
        f.write("║     RAPPORT D'ANALYSE DE LOGS         ║\n")
        f.write("╚═══════════════════════════════════════╝\n\n")
        
        f.write(f"Date du rapport : {datetime.datetime.now()}\n")
        f.write(f"Fichiers analysés : {', '.join(args.log_files)}\n")
        f.write(f"Nombre total de lignes : {global_stats['total_lines']}\n\n")
        
        f.write("--- Répartition par niveau ---\n")
        total = global_stats["total_lines"]
        for level, count in global_stats["levels"].items():
            pct = (count / total * 100) if total > 0 else 0
            f.write(f"{level:<9}: {count:>3} ({pct:>5.1f}%)\n")
            
        f.write("\n--- Erreurs par heure ---\n")
        for hour, count in sorted(global_stats["errors_by_hour"].items()):
            f.write(f"{hour} : {count} erreur(s)\n")
            
        # Détection de pics (Simple: > 5 erreurs/heure)
        f.write("\n--- Détection d'anomalies ---\n")
        peaks = [h for h, c in global_stats["errors_by_hour"].items() if c > 5]
        if peaks:
            f.write(f"⚠️  PIC D'ERREURS DÉTECTÉ sur : {', '.join(peaks)}\n")
        else:
            f.write("✅ Aucun pic anormal détecté (seuil: 5/h)\n")

    print(f"Rapport généré : {report_path}")

    # Option CSV
    if args.csv:
        csv_path = f"{REPORT_DIR}/stats_{timestamp}.csv"
        with open(csv_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["Niveau", "Nombre", "Pourcentage"])
            for level, count in global_stats["levels"].items():
                pct = (count / total * 100) if total > 0 else 0
                writer.writerow([level, count, f"{pct:.1f}%"])
        print(f"Fichier CSV généré : {csv_path}")

    # Option Graphique
    if args.graph:
        graph_path = f"{REPORT_DIR}/graph_{timestamp}.png"
        generate_graph(global_stats, graph_path)

if __name__ == "__main__":
    main()

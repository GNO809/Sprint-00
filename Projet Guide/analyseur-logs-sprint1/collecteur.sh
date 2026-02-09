#!/bin/bash

# Couleurs
RED='\033[0;31m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
LOG_DIR="logs"
REPORT_DIR="rapports"
ARCHIVE_DIR="archives"
DEFAULT_LOG_FILE="$LOG_DIR/exemple.log"

echo -e "${BLUE}=== Démarrage du collecteur de logs ===${NC}"

# Gestion des arguments
LOG_FILE="${1:-$DEFAULT_LOG_FILE}"

# 1. Vérification des dossiers
echo -e "${BLUE}[INFO] Vérification des dossiers...${NC}"
mkdir -p "$LOG_DIR"
mkdir -p "$REPORT_DIR"
mkdir -p "$ARCHIVE_DIR"

# Archiver les anciens rapports
echo -e "${BLUE}[INFO] Archivage des anciens rapports...${NC}"
mv "$REPORT_DIR"/rapport_*.txt "$ARCHIVE_DIR/" 2>/dev/null
mv "$REPORT_DIR"/*.csv "$ARCHIVE_DIR/" 2>/dev/null
mv "$REPORT_DIR"/*.png "$ARCHIVE_DIR/" 2>/dev/null

# 2. Vérification du fichier de logs
if [ ! -f "$LOG_FILE" ]; then
    echo -e "${RED}[ERREUR] Le fichier log $LOG_FILE n'existe pas.${NC}"
    exit 1
fi

# 3. Exécution du script Python
echo -e "${GREEN}[ACTION] Lancement de l'analyse...${NC}"

# On active les options CSV et Graph par défaut dans le script bash
CMD_ARGS="$LOG_FILE --csv --graph"

python analyseur.py $CMD_ARGS

# if command python --version &> /dev/null; then
#     python analyseur.py $CMD_ARGS
# else
#     python3 analyseur.py $CMD_ARGS
# fi

# 4. Vérification du rapport
LATEST_REPORT=$(ls -t "$REPORT_DIR" | grep "rapport_" | head -n 1)



if [ -n "$LATEST_REPORT" ]; then
    echo -e "${GREEN}[SUCCES] Analyse terminée.${NC}"
    echo -e "Rapport : ${REPORT_DIR}/$LATEST_REPORT"
    echo ""
    cat "$REPORT_DIR/$LATEST_REPORT"
else
    echo -e "${RED}[ERREUR] Le rapport n'a pas été généré.${NC}"
fi

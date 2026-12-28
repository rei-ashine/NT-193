#!/usr/bin/bash
#$ -S /usr/bin/bash
# Author: rei-ashine
# DATE: Oct. 20th, 2023
# bash 02_visualize_pisa_scores.sh &>> logs/visualizing.log

set -euo pipefail

echo
echo "========== Executing $(basename "$0") =========="
cd "$(dirname "$0")" || exit
date

if [[ ! -f config ]]; then
	echo "[ERROR] 'config' not found. Run 'cp config.sample config' and set the paths." >&2
	exit 1
fi
# shellcheck disable=SC1091
source config
: "${PISA:?[ERROR] PISA is not set in 'config'.}"

# shellcheck source=/dev/null
source "$(conda info --base)"/etc/profile.d/conda.sh
conda activate nt-193

echo ----------
bash --version
echo
echo ----------
python --version
echo


START=$(date +%s)
echo ----------
echo "Creating scatter plots from PISA score CSV files ..."
shopt -s nullglob
csv_files=("${PISA}"/*.csv)
shopt -u nullglob

if [[ ${#csv_files[@]} -eq 0 ]]; then
	echo "[ERROR] No CSV file was found in '${PISA}'. Check the PISA path in 'config'." >&2
	exit 1
fi

for filename in "${csv_files[@]}"; do
	python scripts/visualize_pisa_scores.py -i "${filename}"
done
wait
echo


END=$(date +%s)
echo --------------------
PT=$((END - START))
H=$((PT / 3600))
PT=$((PT % 3600))
M=$((PT / 60))
S=$((PT % 60))
echo "Execution time for $(basename "$0") : ${H}:${M}:${S}"
wait
echo ====================
echo

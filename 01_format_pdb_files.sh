#!/usr/bin/bash
#$ -S /usr/bin/bash
# Author: rei-ashine
# DATE: Sep. 25th, 2023
# UPDATE: Oct. 11th, 2023
# bash 01_format_pdb_files.sh &>> logs/formatting.log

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
: "${PDB:?[ERROR] PDB is not set in 'config'.}"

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
echo "Formatting PDB files to compatible versions for PDBePISA ..."
shopt -s nullglob
pdb_files=("${PDB}"/*.pdb)
shopt -u nullglob

if [[ ${#pdb_files[@]} -eq 0 ]]; then
	echo "[ERROR] No PDB file was found in '${PDB}'. Check the PDB path in 'config'." >&2
	exit 1
fi

for filename in "${pdb_files[@]}"; do
	folder=$(basename "${filename%/*}")
	python scripts/format_pdb_file.py -i "${filename}" -o "data/Formatted/${folder}"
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

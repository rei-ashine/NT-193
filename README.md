# NT-193
Author: rei-ashine<br>
DATE: Oct. 10th, 2023<br>
UPDATE: Oct. 30th, 2023<br>

---
Scripts for
01. Formatting a PDB file<br>
USAGE: `bash 01_format_pdb_files.sh &>> logs/formatting.log`<br>
[NOTE]: Before running the shell script,<br>
you should do `cp config.sample config` and change the path<br>
to the directory containing the pdb files you want to format in the config file.

02. Creating scatter plots from PISA score CSV files<br>
USAGE: `bash 02_visualize_pisa_scores.sh &>> logs/visualizing.log`<br>
[NOTE]: Before running the shell script,<br>
you should change the path to the directory containing<br>
the PISA score CSV files you want to visualize in the config file.

---
## Installing Dependencies
All dependencies can be installed with conda.<br>
An environment file is provided :
```bash
conda env create -f environment.yml
```
Once the environment is created,<br>
it can be used at any time (without having to download everything again) :
```bash
conda activate nt-193
```
Exit the running virtual environment :
```bash
conda deactivate
```
Delete the virtual environment :
```bash
conda remove -n nt-193 --all
```

## Setting up Jupyter Notebook
Add a virtual environment to the kernel of Jupyter Notebook :
```bash
ipython kernel install --user --name nt-193
```
Confirm that "nt-193" is included in "Available kernels" :
```bash
jupyter kernelspec list
```

---
## Antibody Residue Modification Protocol
![image](./data/PNG/Antibody_residue_modification_protocol_20231018.png)

---
## Source Structure
The starting structure is PDB entry **7E5O**,<br>
the crystal structure of the SARS-CoV-2 receptor-binding domain<br>
in complex with antibody NT-193.<br>
Please cite the original entry when reusing the structures in this repository.

## External Tools
The scripts here only convert file formats and draw figures.<br>
The steps below are carried out with external tools<br>
and are **not** reproducible from this repository alone :

| Step | Tool |
| --- | --- |
| Structure modelling and energy minimisation | MolDesk |
| Interface scoring (buried area, ΔiG, NHB, NSB, CSS) | PDBePISA |
| Interface diagrams | PDBsum |
| Structure visualisation and movies | PyMOL |

The PISA score CSV files under `data/GoogleSheets` are exported from<br>
PDBePISA results pasted into Google Sheets and tidied with<br>
`scripts/format_pisa_data.gs`.

---
## Known Limitations
- **Residue name of phosphotyrosine.** The mutated structures use `TYP`,
  the name MolDesk writes, while the wwPDB Chemical Component Dictionary
  code for O-phosphotyrosine is `PTR`. Phosphoserine, by contrast, uses the
  standard `SEP`. The files are kept as they are because the committed PISA
  scores were calculated from them; renaming the residue would require
  re-running PDBePISA. Affected: `data/Formatted/H-TYR_104` and
  `data/Formatted/H-Tyr104Met_and_H-Ser56Cys_and_H-TYR_33`, and the
  corresponding `p.*Typ` rows in `data/GoogleSheets`.
- **Repository size.** The PyMOL movies under `data/PyMOL/movies` are about
  21 MB each and dominate the clone size. They are kept for the record;
  new movies should be added as MP4 rather than GIF.
- **Figure fonts.** The figures are drawn with Times New Roman. On a machine
  without it the scripts fall back to another serif font and say so, so
  figures may not be pixel-identical across machines.
- **`config` is not tracked.** It is git-ignored, so the paths in it have to
  be set on every clone.

---
## License
MIT License. See [LICENSE](./LICENSE).

---
## Directory Structure
```
.
├── README.md
├── 01_format_pdb_files.sh
├── 02_visualize_pisa_scores.sh
├── Jupyter-Notebooks
│   └── visualize_PISA_scores.ipynb
├── commands
│   └── PyMOL
├── data
│   ├── 7E5O
│   ├── Formatted
│   ├── MolDesk
│   │   └── mutations
│   │       ├── Heavy
│   │       └── Light
│   ├── PISA
│   ├── PNG
│   ├── GoogleSheets
│   ├── PDBsum
│   └── PyMOL
├── logs
│   ├── formatting.log
│   └── visualizing.log
├── scripts
│   ├── format_pdb_file.py
│   ├── format_pisa_data.gs
│   └── visualize_pisa_scores.py
├── .github
│   └── workflows
│       └── lint.yml
├── LICENSE
├── config
├── config.sample
└── environment.yml
```

# Author: rei-ashine

"""
Regression tests for the analysis scripts.

The committed results under "data" are the reference: a change that alters a
formatted PDB file or a figure title has to be deliberate, and these tests
make such a change visible.
"""

import pathlib
import subprocess
import sys

import pytest


ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"

sys.path.insert(0, str(SCRIPTS))

# pylint: disable=wrong-import-position
import visualize_pisa_scores as viz  # noqa: E402


def run_formatter(*arguments):
    """
    Run format_pdb_file.py and return the completed process.
    """
    return subprocess.run(
        [sys.executable, str(SCRIPTS / "format_pdb_file.py"), *arguments],
        capture_output=True, text=True, check=False)


def test_formatter_reproduces_the_committed_output(tmp_path):
    """
    Formatting the MolDesk structure must reproduce the committed result.
    """
    source = ROOT / "data" / "MolDesk" / "7e5o_GlobalMinimized.pdb"
    expected = (ROOT / "data" / "Formatted" / "MolDesk"
                / "7e5o_GlobalMinimized_formatted.pdb")

    result = run_formatter("-i", str(source), "-o", str(tmp_path))
    assert result.returncode == 0, result.stderr

    produced = tmp_path / "7e5o_GlobalMinimized_formatted.pdb"
    assert produced.read_bytes() == expected.read_bytes()


def test_formatter_skips_an_output_that_already_exists(tmp_path):
    """
    A second run must leave the output alone and still succeed, so that the
    batch script does not stop at a file processed in an earlier run.
    """
    source = ROOT / "data" / "MolDesk" / "7e5o_GlobalMinimized.pdb"

    assert run_formatter("-i", str(source), "-o", str(tmp_path)).returncode == 0
    produced = tmp_path / "7e5o_GlobalMinimized_formatted.pdb"
    before = produced.read_bytes()

    result = run_formatter("-i", str(source), "-o", str(tmp_path))
    assert result.returncode == 0
    assert "[SKIP]" in result.stdout
    assert produced.read_bytes() == before


def test_formatter_rejects_a_missing_input(tmp_path):
    """
    A missing input must stop the script instead of producing an empty result.
    """
    result = run_formatter("-i", str(tmp_path / "absent.pdb"), "-o", str(tmp_path))
    assert result.returncode != 0
    assert "[ERROR]" in result.stderr


# The expected titles of the PISA score CSV files held in the repository.
KNOWN_TITLES = {
    "Mutate_7e5o_GlobalMinimized_H-TYR_104":
        "Mutation of antibody residues at \n[ p.Tyr104 ] in Heavy chain",
    "Mutate_7e5o_GlobalMinimized_L-SER_68":
        "Mutation of antibody residues at \n[ p.Ser68 ] in Light chain",
    "Mutate_7e5o_GlobalMinimized_L-PHE_94":
        "Mutation of antibody residues at \n[ p.Phe94 ] in Light chain",
    "Mutate_7e5o_GlobalMinimized_H-TYR_104_MET_and_then_H-SER_56":
        "Mutation of antibody residues at \n"
        "[ p.Tyr104Met, p.Ser56 ] in Heavy chain",
    "Mutate_7e5o_GlobalMinimized_H-TYR_104_MET_and_H-SER_56_CYS_and_H-TYR_33":
        "Mutation of antibody residues at \n"
        "[ p.Tyr104Met, p.Ser56Cys, p.Tyr33 ] in Heavy chain",
}


@pytest.mark.parametrize("name,expected", sorted(KNOWN_TITLES.items()))
def test_build_title_of_a_committed_csv(name, expected):
    """
    The titles of the figures already published must not change silently.
    """
    assert viz.build_title(name) == expected


def test_every_committed_csv_has_a_title():
    """
    Every PISA score CSV in the repository must yield a title, so that a new
    file with an unexpected name is noticed here and not in a finished figure.
    """
    stems = sorted(path.stem
                   for path in (ROOT / "data" / "GoogleSheets").glob("*.csv"))
    assert stems, "no PISA score CSV file was found"
    for stem in stems:
        assert viz.build_title(stem).startswith("Mutation of antibody residues")


def test_build_title_names_both_chains():
    """
    A file covering both chains must name both. Before this was fixed the
    title carried the chain of the last mutation site only.
    """
    title = viz.build_title(
        "Mutate_7e5o_GlobalMinimized_H-TYR_104_MET_and_L-SER_68")
    assert title.endswith("[ p.Tyr104Met, p.Ser68 ] in Heavy and Light chains")


@pytest.mark.parametrize("name", [
    "SomeUnrelatedFileName",
    "Mutate_7e5o_GlobalMinimized_without_a_mutation_site",
])
def test_build_title_rejects_an_unknown_name(name):
    """
    An unexpected file name must raise a message that says which file it was.
    """
    with pytest.raises(ValueError, match=r"\[ERROR\]"):
        viz.build_title(name)

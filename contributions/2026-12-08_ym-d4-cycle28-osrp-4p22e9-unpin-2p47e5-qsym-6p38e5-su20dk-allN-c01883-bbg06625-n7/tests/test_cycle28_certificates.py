import json
import re
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERIFIER = ROOT / "python" / "verify_cycle28_exact.py"
LEAN_FILE = ROOT / "lean" / "Cycle28Certificates.lean"


def _run_verifier() -> dict:
    proc = subprocess.run(
        [sys.executable, "-W", "error", str(VERIFIER)],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(proc.stdout)


def test_1_verifier_all_8_certificates_pass():
    data = _run_verifier()
    assert data["cycle"] == 28
    assert data["all_passed"] is True
    assert len(data["certificates"]) == 8
    assert len(data["sha256_16"]) == 16


def test_2_strict_zero_float_ast_audit():
    data = _run_verifier()
    assert data["ast_audit"] == {"float_literals": 0, "float_calls": 0, "ast_div": 0}


def test_3_trackA_osrp_4p22e9_unpin_2p47e5_and_qsym_6p38e5():
    data = _run_verifier()
    c1, c2, c3 = data["certificates"][0], data["certificates"][1], data["certificates"][2]
    assert Fraction(c1["OSRP_m36_2hop"]) > Fraction(42, 10000000000)
    assert Fraction(c1["OSRP_m36_1hop"]) > Fraction(34, 10000000000)
    assert Fraction(c2["OSRP_unpin_2hop"]) > Fraction(24, 1000000)
    assert Fraction(c2["OSRP_unpin_1hop"]) > Fraction(21, 1000000)
    assert Fraction(c3["Qsym_a14_gamma2"]) < Fraction(80, 100)
    assert Fraction(c3["Qsym_a14_m6_C14"]) > Fraction(63, 1000000)


def test_4_trackB_su20dk_allN_sub190_and_bbg06625():
    data = _run_verifier()
    c4, c5, c6 = data["certificates"][3], data["certificates"][4], data["certificates"][5]
    assert Fraction(c4["SU20_HK_gamma"]) > Fraction(10132119, 100000000)
    assert Fraction(c5["AllN_C0_ge50"]) < Fraction(190, 100)
    assert Fraction(c5["AllN_C0_ge20"]) < 2
    assert Fraction(c6["SU3_Wilson_BBG_beta_cert"]) == Fraction(6625, 10000)


def test_5_trackC_L12_osrp_n7_sweep_and_nonsimple_L6():
    data = _run_verifier()
    c7, c8 = data["certificates"][6], data["certificates"][7]
    assert Fraction(c7["CureII_L12_rms8"]) < Fraction(214, 10000)
    assert Fraction(c7["Wilson_n7_direct_schur_eps"]) > Fraction(6630, 10000000)
    assert int(c8["NonSimple_L6_orbits_audited"]) == 26
    assert int(c8["NonSimple_L6_K4_passing"]) == 2


def test_6_lean_source_no_sorry_no_axioms_no_nested_comment():
    src = LEAN_FILE.read_text(encoding="utf-8")
    code_only = re.sub(r"/-.*?-/", "", src, flags=re.S)
    assert "sorry" not in code_only
    assert "axiom " not in code_only
    assert "+/-" not in src
    assert src.count("#print axioms ") == 5


def test_7_deterministic_sha256_hash():
    d1 = _run_verifier()
    d2 = _run_verifier()
    assert d1["sha256_16"] == d2["sha256_16"]

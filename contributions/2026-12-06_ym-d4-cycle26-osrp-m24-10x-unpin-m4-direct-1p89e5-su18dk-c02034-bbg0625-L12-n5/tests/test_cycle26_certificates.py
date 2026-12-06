import json
import re
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERIFIER = ROOT / "python" / "verify_cycle26_exact.py"
LEAN_FILE = ROOT / "lean" / "Cycle26Certificates.lean"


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
    assert data["cycle"] == 26
    assert data["all_passed"] is True
    assert len(data["certificates"]) == 8
    assert len(data["sha256_16"]) == 16


def test_2_strict_zero_float_ast_audit():
    data = _run_verifier()
    assert data["ast_audit"] == {"float_literals": 0, "float_calls": 0, "ast_div": 0}


def test_3_trackA_osrp_m24_unpin_m4_and_qsym_1p89e5():
    data = _run_verifier()
    c1 = data["certificates"][0]
    c2 = data["certificates"][1]
    c3 = data["certificates"][2]
    assert int(c1["OSRP_m_min_zero_margin"]) == 24
    assert Fraction(c1["OSRP_gamma32_star"]) < Fraction(44, 100)
    assert Fraction(c2["OSRP_unpin_m4_inf"]) < 1
    assert Fraction(c2["OSRP_unpin_best_2hop"]) > Fraction(28, 10000000)
    assert Fraction(c3["DIRECT_m3_PerStep_SIG"]) > Fraction(1, 100000)
    assert Fraction(c3["DIRECT_m4_C14_1hop"]) > Fraction(1, 100000)
    assert Fraction(c3["DIRECT_m5_PerStep_2hop"]) > Fraction(188, 10000000)


def test_4_trackB_bbg0625_su18dk_and_allN_sub210():
    data = _run_verifier()
    c4 = data["certificates"][3]
    c5 = data["certificates"][4]
    c6 = data["certificates"][5]
    assert Fraction(c4["SU3_Wilson_BBG_beta_cert"]) == Fraction(625, 1000)
    assert Fraction(c5["SU18_HK_gamma_peak"]) > Fraction(10132119, 100000000)
    assert Fraction(c5["SU19_HK_gamma"]) == Fraction(1, 10)
    assert Fraction(c6["AllN_C0_ge50"]) < Fraction(210, 100)
    assert Fraction(c6["AllN_C0_ge20"]) < Fraction(225, 100)
    assert Fraction(c6["AllN_C0_hybrid_ge15"]) < Fraction(225, 100)


def test_5_trackC_L12_0p83pct_n5_reversal_and_site_osrp_m2():
    data = _run_verifier()
    c7 = data["certificates"][6]
    c8 = data["certificates"][7]
    assert Fraction(c7["SchurOa4_L12_rms_8sh"]) < Fraction(1, 100)
    assert Fraction(193, 100) <= Fraction(c7["SchurOa4_all4_Oa2_gP2"]) <= Fraction(201, 100)
    assert Fraction(c8["Wilson_n5_direct_schur_eps"]) > Fraction(7100, 10000000)
    assert Fraction(c8["Tri50Chair50_bare_m2"]) < 1
    assert Fraction(c8["Tri50Chair50_bare_m3"]) < Fraction(92, 100)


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

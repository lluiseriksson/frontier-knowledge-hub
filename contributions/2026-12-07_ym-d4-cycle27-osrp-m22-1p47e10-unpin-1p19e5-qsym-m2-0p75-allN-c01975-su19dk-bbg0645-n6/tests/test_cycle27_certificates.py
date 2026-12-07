import json
import re
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERIFIER = ROOT / "python" / "verify_cycle27_exact.py"
LEAN_FILE = ROOT / "lean" / "Cycle27Certificates.lean"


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
    assert data["cycle"] == 27
    assert data["all_passed"] is True
    assert len(data["certificates"]) == 8
    assert len(data["sha256_16"]) == 16


def test_2_strict_zero_float_ast_audit():
    data = _run_verifier()
    assert data["ast_audit"] == {"float_literals": 0, "float_calls": 0, "ast_div": 0}


def test_3_trackA_osrp_m22_unpin_1p19e5_and_direct_m2():
    data = _run_verifier()
    c1 = data["certificates"][0]
    c2 = data["certificates"][1]
    c3 = data["certificates"][2]
    assert int(c1["OSRP_m_min_zero_margin"]) == 22
    assert Fraction(c1["OSRP_zero_margin_eps24_2hop"]) > Fraction(1, 10000000000)
    assert Fraction(c1["OSRP_zero_margin_eps24_1hop"]) > Fraction(1, 10000000000)
    assert Fraction(c2["OSRP_unpin_best_2hop"]) > Fraction(1, 100000)
    assert Fraction(c2["OSRP_unpin_min_g4"]) < Fraction(65, 100)
    assert Fraction(c3["DIRECT_2shell_gamma2"]) < Fraction(76, 100)
    assert Fraction(c3["DIRECT_std_m6_PerStep_1hop"]) > Fraction(16, 1000000)


def test_4_trackB_allN_sub200_su19dk_and_bbg0645():
    data = _run_verifier()
    c4 = data["certificates"][3]
    c5 = data["certificates"][4]
    c6 = data["certificates"][5]
    assert Fraction(c4["AllN_C0_ge50"]) < 2
    assert Fraction(c4["AllN_C0_ge20"]) < Fraction(210, 100)
    assert Fraction(c4["AllN_C0_pure_ge15"]) < Fraction(217, 100)
    assert Fraction(c5["SU19_HK_gamma_peak"]) > Fraction(10132119, 100000000)
    assert Fraction(c5["SU20_HK_gamma_peak"]) == Fraction(10085, 100000)
    assert Fraction(c6["SU3_Wilson_BBG_beta_cert"]) == Fraction(645, 1000)


def test_5_trackC_2415orbits_n6_osrp_sweep_and_live_cureII():
    data = _run_verifier()
    c7 = data["certificates"][6]
    c8 = data["certificates"][7]
    assert int(c7["SiteOSRP_orbits_audited_m3_to_8"]) == 2415
    assert Fraction(c7["Wilson_L12_bare_m2"]) < Fraction(77, 100)
    assert Fraction(c8["Wilson_n6_direct_schur_eps"]) > Fraction(6820, 10000000)
    assert Fraction(c8["CureII_a050_L8_rms_isotropy"]) <= Fraction(15, 1000)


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

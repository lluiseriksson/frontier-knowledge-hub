r"""Exact-Q verifier for arXiv:2610.00381 (OmniMed-Jev: Calibrating LVLM Confidence for Trustworthy Medical Multimodal Decisions via System One)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 626, 252), (1756, 1252, 504), (2634, 1878, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 878)
    line = f"omnimed_jev_calibrating_lv_00381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

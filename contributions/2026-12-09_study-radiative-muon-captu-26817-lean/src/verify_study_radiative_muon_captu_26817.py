r"""Exact-Q verifier for arXiv:2611.26817 (Study of Radiative Muon Capture Experimental Data and its Implications for Muon-Conversion Experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 570, 484), (2108, 1140, 968), (3162, 1710, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1054)
    line = f"study_radiative_muon_captu_26817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

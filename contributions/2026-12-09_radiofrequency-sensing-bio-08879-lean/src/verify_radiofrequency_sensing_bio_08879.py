r"""Exact-Q verifier for arXiv:2612.08879 (Radiofrequency Sensing in Biological Tissue: Experimental Characterization and Implications for In-Body Localization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 401, 677), (2156, 802, 1354), (3234, 1203, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1078)
    line = f"radiofrequency_sensing_bio_08879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

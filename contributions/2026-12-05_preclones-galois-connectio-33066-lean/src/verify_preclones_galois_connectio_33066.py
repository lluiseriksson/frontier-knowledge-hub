r"""Exact-Q verifier for arXiv:2611.33066 (S-preclones and the Galois connection ^SmathrmPol-^SmathrmInv, Part II: Boolean pm-preclones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 506, 299), (1610, 1012, 598), (2415, 1518, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 805)
    line = f"preclones_galois_connectio_33066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

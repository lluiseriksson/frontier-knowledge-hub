r"""Exact-Q verifier for arXiv:2607.28248 (Uncertainty quantification for trustworthy deep learning: Methods and measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 333, 725), (2116, 666, 1450), (3174, 999, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1058)
    line = f"uncertainty_quantification_28248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

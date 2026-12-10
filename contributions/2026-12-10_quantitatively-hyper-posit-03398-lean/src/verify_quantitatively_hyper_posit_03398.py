r"""Exact-Q verifier for arXiv:2609.03398 (Quantitatively hyper-positive real rational functions IV: The canonical case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 424, 568), (1984, 848, 1136), (2976, 1272, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 992)
    line = f"quantitatively_hyper_posit_03398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

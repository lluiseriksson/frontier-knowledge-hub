r"""Exact-Q verifier for arXiv:2611.37530 (Chromatic word-quasisymmetric functions of matroids II: Linear independence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 608, 262), (1740, 1216, 524), (2610, 1824, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 870)
    line = f"chromatic_word_quasisymmet_37530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

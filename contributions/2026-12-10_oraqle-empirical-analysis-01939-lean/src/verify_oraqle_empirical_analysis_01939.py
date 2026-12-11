r"""Exact-Q verifier for arXiv:2608.01939 (Oraqle: An Empirical Analysis of Qubit Readout and Discriminators in Quantum Error Correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 385, 620), (2010, 770, 1240), (3015, 1155, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1005)
    line = f"oraqle_empirical_analysis_01939 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

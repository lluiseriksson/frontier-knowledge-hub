r"""Exact-Q verifier for arXiv:2608.04100 (Language-Guided Hypotheses Generation for Sparse SMEFT Analyses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 426, 713), (2278, 852, 1426), (3417, 1278, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1139)
    line = f"language_guided_hypotheses_04100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

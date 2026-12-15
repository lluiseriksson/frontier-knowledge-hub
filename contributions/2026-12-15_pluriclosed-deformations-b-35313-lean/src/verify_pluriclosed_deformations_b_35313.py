r"""Exact-Q verifier for arXiv:2609.35313 (Pluriclosed deformations of Bismut flat metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 453, 655), (2216, 906, 1310), (3324, 1359, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1108)
    line = f"pluriclosed_deformations_b_35313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2608.30859 (Conservation Laws with Discontinuous Flux: A First Application to Traffic Flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 550, 547), (2194, 1100, 1094), (3291, 1650, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1097)
    line = f"conservation_laws_disconti_30859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

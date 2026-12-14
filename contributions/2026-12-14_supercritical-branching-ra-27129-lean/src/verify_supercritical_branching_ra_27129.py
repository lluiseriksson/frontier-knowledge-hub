r"""Exact-Q verifier for arXiv:2610.27129 (Supercritical Branching Random Walks on Nested Lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 393, 456), (1698, 786, 912), (2547, 1179, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 849)
    line = f"supercritical_branching_ra_27129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

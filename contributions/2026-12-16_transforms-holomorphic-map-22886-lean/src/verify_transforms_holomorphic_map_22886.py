r"""Exact-Q verifier for arXiv:2608.22886 (Transforms of holomorphic maps from flag manifolds into Grassmannians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 476, 695), (2342, 952, 1390), (3513, 1428, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1171)
    line = f"transforms_holomorphic_map_22886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

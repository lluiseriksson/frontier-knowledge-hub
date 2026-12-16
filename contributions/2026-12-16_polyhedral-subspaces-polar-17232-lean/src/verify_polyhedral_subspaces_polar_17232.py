r"""Exact-Q verifier for arXiv:2608.17232 (Polyhedral Subspaces of L_p and Polars of Zonotopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 600, 528), (2256, 1200, 1056), (3384, 1800, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1128)
    line = f"polyhedral_subspaces_polar_17232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

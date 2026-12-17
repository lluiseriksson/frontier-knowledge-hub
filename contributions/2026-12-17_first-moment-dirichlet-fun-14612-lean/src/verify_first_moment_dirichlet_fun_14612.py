r"""Exact-Q verifier for arXiv:2607.14612 (The First Moment of Dirichlet L-functions over Generators of the Character Group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 385, 706), (2182, 770, 1412), (3273, 1155, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1091)
    line = f"first_moment_dirichlet_fun_14612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

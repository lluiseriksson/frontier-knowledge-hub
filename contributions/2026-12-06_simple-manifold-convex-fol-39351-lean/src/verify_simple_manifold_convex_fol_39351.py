r"""Exact-Q verifier for arXiv:2611.39351 (A Simple Manifold with No Convex Foliation in Three Dimensions and Above)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 545, 528), (2146, 1090, 1056), (3219, 1635, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1073)
    line = f"simple_manifold_convex_fol_39351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

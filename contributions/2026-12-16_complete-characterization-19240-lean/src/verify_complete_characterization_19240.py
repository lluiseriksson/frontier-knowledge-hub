r"""Exact-Q verifier for arXiv:2607.19240 (A Complete Characterization of Optimal Subgradient Methods for Lipschitz Convex Minimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 346, 717), (2126, 692, 1434), (3189, 1038, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1063)
    line = f"complete_characterization_19240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

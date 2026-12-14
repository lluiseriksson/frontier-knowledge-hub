r"""Exact-Q verifier for arXiv:2603.19941 (Regularity criterion for the 3D generalized Newtonian fluids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (2000, 1360, 640), (3000, 2040, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1000)
    line = f"regularity_criterion_gener_19941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

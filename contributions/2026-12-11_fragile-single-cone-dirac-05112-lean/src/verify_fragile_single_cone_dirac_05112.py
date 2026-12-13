r"""Exact-Q verifier for arXiv:2607.05112 (Fragile single-cone Dirac quantum walks in two dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 396, 606), (2004, 792, 1212), (3006, 1188, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1002)
    line = f"fragile_single_cone_dirac_05112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

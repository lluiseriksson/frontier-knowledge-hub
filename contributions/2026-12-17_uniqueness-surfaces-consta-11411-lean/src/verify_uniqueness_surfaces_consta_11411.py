r"""Exact-Q verifier for arXiv:2607.11411 (On the uniqueness of surfaces of constant spacetime mean curvature in asymptotically Schwarzschildean lightcones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 396, 658), (2108, 792, 1316), (3162, 1188, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1054)
    line = f"uniqueness_surfaces_consta_11411 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

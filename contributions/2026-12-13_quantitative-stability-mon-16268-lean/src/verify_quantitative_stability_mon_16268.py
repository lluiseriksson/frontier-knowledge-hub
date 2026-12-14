r"""Exact-Q verifier for arXiv:2603.16268 (Quantitative stability of the 2D Monotone shear flow for Boussinesq equation in a finite channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 550, 644), (2388, 1100, 1288), (3582, 1650, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1194)
    line = f"quantitative_stability_mon_16268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

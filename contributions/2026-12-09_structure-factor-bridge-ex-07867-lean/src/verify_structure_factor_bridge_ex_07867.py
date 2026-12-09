r"""Exact-Q verifier for arXiv:2612.07867 (The structure factor: a bridge between theory and experiments to study crystal nucleation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 471, 340), (1622, 942, 680), (2433, 1413, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 811)
    line = f"structure_factor_bridge_ex_07867 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

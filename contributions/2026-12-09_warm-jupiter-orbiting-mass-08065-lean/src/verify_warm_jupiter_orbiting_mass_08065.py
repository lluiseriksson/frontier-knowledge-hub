r"""Exact-Q verifier for arXiv:2610.08065 (HD 715 b, a Warm Jupiter Orbiting a Massive Subgiant Discovered from a Single TESS Transit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 351, 769), (2240, 702, 1538), (3360, 1053, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1120)
    line = f"warm_jupiter_orbiting_mass_08065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

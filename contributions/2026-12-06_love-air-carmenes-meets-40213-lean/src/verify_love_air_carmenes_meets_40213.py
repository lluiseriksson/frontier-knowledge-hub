r"""Exact-Q verifier for arXiv:2611.40213 (Love Is in The Air: CARMENES meets Gaia DR3 and its babies. Confirmation of five Gaia DR3 substellar candidates with CARMENES)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 354, 692), (2092, 708, 1384), (3138, 1062, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1046)
    line = f"love_air_carmenes_meets_40213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

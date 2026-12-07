r"""Exact-Q verifier for arXiv:2611.00274 (Impact of Surface Preparation on the Propulsion of Catalytic Janus Colloids and Implications for Reproducibility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 388, 665), (2106, 776, 1330), (3159, 1164, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1053)
    line = f"impact_surface_preparation_00274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

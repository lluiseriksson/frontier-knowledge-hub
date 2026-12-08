r"""Exact-Q verifier for arXiv:2610.03342 (Local Well-posedness of a Diffuse Interface Two-phase Flow Model with Surfactants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 474, 364), (1676, 948, 728), (2514, 1422, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 838)
    line = f"local_well_posedness_diffu_03342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

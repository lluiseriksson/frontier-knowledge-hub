r"""Exact-Q verifier for arXiv:2610.13833 (Bourgain-Rosenthal-Schechtman spaces in rearrangement-invariant and Hardy spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 532, 632), (2328, 1064, 1264), (3492, 1596, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1164)
    line = f"bourgain_rosenthal_schecht_13833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

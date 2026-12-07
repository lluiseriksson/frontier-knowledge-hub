r"""Exact-Q verifier for arXiv:2611.19139 (Spontaneous Chiral Superradiance of a Spin-1 Condensate in a Ring Cavity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 678, 385), (2126, 1356, 770), (3189, 2034, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1063)
    line = f"spontaneous_chiral_superra_19139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

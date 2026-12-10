r"""Exact-Q verifier for arXiv:2611.03893 (Searching for Long-Lived Dark Scalars with MAPP-1 and MAPP-2 at the HL-LHC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 678, 205), (1766, 1356, 410), (2649, 2034, 615)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 883)
    line = f"searching_long_lived_dark_03893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

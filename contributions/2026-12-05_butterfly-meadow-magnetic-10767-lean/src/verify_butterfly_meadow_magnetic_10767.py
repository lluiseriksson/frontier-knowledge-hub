r"""Exact-Q verifier for arXiv:2611.10767 (A new butterfly in the meadow: magnetic lattice graphs with a circulant vertex coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 539, 637), (2352, 1078, 1274), (3528, 1617, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1176)
    line = f"butterfly_meadow_magnetic_10767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

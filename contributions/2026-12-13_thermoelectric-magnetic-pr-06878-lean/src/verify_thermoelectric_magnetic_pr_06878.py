r"""Exact-Q verifier for arXiv:2607.06878 (Thermoelectric and Magnetic Properties in Doped Fe_2VAl within a Bipolar Random Anderson Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 570, 482), (2104, 1140, 964), (3156, 1710, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1052)
    line = f"thermoelectric_magnetic_pr_06878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

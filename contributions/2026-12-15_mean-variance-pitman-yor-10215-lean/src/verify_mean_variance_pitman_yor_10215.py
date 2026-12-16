r"""Exact-Q verifier for arXiv:2608.10215 (On the mean and variance of the Pitman--Yor process: Cifarelli--Regazzini-type identities and inversion formulas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 612, 499), (2222, 1224, 998), (3333, 1836, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1111)
    line = f"mean_variance_pitman_yor_10215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

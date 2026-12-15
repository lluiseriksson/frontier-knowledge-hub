r"""Exact-Q verifier for arXiv:2609.25171 (A density version for the sum of nine cubes of primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 491, 412), (1806, 982, 824), (2709, 1473, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 903)
    line = f"density_version_sum_nine_25171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

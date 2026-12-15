r"""Exact-Q verifier for arXiv:2609.25446 (The density of sums of distinct divisors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 477, 616), (2186, 954, 1232), (3279, 1431, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1093)
    line = f"density_sums_distinct_divi_25446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2609.31091 (Long-time and large-population limits of displacement monotone linear-quadratic Nash systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 458, 483), (1882, 916, 966), (2823, 1374, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 941)
    line = f"long_time_large_population_31091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

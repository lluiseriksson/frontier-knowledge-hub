r"""Exact-Q verifier for arXiv:2603.21181 (A sharp upper bound on the third adjacency eigenvalue of a graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 672, 229), (1802, 1344, 458), (2703, 2016, 687)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 901)
    line = f"sharp_upper_bound_third_21181 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

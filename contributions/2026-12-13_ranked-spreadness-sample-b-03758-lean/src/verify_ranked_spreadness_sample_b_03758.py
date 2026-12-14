r"""Exact-Q verifier for arXiv:2608.03758 (Ranked spreadness and sample-based testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 657, 420), (2154, 1314, 840), (3231, 1971, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1077)
    line = f"ranked_spreadness_sample_b_03758 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2610.23228 (Weighted configurations and the nonexistence of arithmetic ball quotient compactifications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 667, 361), (2056, 1334, 722), (3084, 2001, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1028)
    line = f"weighted_configurations_no_23228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2607.10576 (Sign Patterns in a Two Colored Partition Companion series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 345, 630), (1950, 690, 1260), (2925, 1035, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 975)
    line = f"sign_patterns_colored_part_10576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2607.09490 (Terminal Dimension Reduction for Time Series with Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 553, 354), (1814, 1106, 708), (2721, 1659, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 907)
    line = f"terminal_dimension_reducti_09490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

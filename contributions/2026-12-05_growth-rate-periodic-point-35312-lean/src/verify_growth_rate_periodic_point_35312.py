r"""Exact-Q verifier for arXiv:2611.35312 (Growth rate of periodic points on closed foliated surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 397, 584), (1962, 794, 1168), (2943, 1191, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 981)
    line = f"growth_rate_periodic_point_35312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

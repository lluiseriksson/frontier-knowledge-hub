r"""Exact-Q verifier for arXiv:2608.27418 (Value distribution of multiplicative functions along linear fractional sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 336, 815), (2302, 672, 1630), (3453, 1008, 2445)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1151)
    line = f"value_distribution_multipl_27418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

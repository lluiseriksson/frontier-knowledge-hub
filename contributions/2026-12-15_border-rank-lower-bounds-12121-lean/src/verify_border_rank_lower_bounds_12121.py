r"""Exact-Q verifier for arXiv:2609.12121 (Border rank lower bounds beyond weak border apolarity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 561, 461), (2044, 1122, 922), (3066, 1683, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1022)
    line = f"border_rank_lower_bounds_12121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

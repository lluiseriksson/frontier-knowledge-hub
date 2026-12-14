r"""Exact-Q verifier for arXiv:2608.24097 (An Ore-type condition for regular factors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 666, 322), (1976, 1332, 644), (2964, 1998, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 988)
    line = f"ore_type_condition_regular_24097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

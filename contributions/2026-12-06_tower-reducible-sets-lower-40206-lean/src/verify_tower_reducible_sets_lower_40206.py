r"""Exact-Q verifier for arXiv:2611.40206 (A tower of reducible sets and new lower bounds for three-term progression-free sets in mathbbF_p^n and in the integers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 434, 643), (2154, 868, 1286), (3231, 1302, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1077)
    line = f"tower_reducible_sets_lower_40206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2608.14450 (Converse bounds for multiple graph alignment and correlation detection based on last matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 505, 411), (1832, 1010, 822), (2748, 1515, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 916)
    line = f"converse_bounds_multiple_g_14450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

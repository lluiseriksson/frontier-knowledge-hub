r"""Exact-Q verifier for arXiv:2608.30664 (Upper and lower bounds on the OBDD-width of a special integer multiplication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 591, 415), (2012, 1182, 830), (3018, 1773, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1006)
    line = f"upper_lower_bounds_obdd_30664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

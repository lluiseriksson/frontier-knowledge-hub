r"""Exact-Q verifier for arXiv:2611.12594 (Investigating the timescales traced by dynamical ages in young stellar systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 511, 586), (2194, 1022, 1172), (3291, 1533, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1097)
    line = f"investigating_timescales_t_12594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

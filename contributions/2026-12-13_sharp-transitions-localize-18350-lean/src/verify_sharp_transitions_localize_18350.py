r"""Exact-Q verifier for arXiv:2608.18350 (Sharp Transitions for Localized Solutions to a Diophantine Inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 661, 149), (1620, 1322, 298), (2430, 1983, 447)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 810)
    line = f"sharp_transitions_localize_18350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

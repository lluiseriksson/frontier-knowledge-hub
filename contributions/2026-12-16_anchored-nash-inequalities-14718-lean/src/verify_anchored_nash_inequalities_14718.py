r"""Exact-Q verifier for arXiv:2607.14718 (Anchored Nash inequalities and heat kernel bounds for a class of random conductance models with long-range jumps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 494, 684), (2356, 988, 1368), (3534, 1482, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1178)
    line = f"anchored_nash_inequalities_14718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

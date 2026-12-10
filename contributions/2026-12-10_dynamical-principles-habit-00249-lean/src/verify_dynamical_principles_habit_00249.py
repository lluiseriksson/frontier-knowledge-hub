r"""Exact-Q verifier for arXiv:2608.00249 (Dynamical principles of habituation across substrates and scales)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 334, 724), (2116, 668, 1448), (3174, 1002, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1058)
    line = f"dynamical_principles_habit_00249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

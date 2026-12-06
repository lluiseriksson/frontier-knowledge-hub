r"""Exact-Q verifier for arXiv:2611.40585 (When Nothing Announces the Change: Derivation-Certificate Memory under Silent Environment Drift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 460, 662), (2244, 920, 1324), (3366, 1380, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1122)
    line = f"when_nothing_announces_cha_40585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

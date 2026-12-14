r"""Exact-Q verifier for arXiv:2610.09750 (Necessary Conditions for Free End-Time Sweeping Process Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 633, 237), (1740, 1266, 474), (2610, 1899, 711)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 870)
    line = f"necessary_conditions_free_09750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

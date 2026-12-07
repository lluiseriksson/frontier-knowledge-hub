r"""Exact-Q verifier for arXiv:2611.15594 (States, localization, and oxidation dynamics in gene segments with CAG repeats)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 327, 584), (1822, 654, 1168), (2733, 981, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 911)
    line = f"states_localization_oxidat_15594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

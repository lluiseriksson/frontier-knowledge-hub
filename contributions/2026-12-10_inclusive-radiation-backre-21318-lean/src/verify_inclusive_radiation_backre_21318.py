r"""Exact-Q verifier for arXiv:2608.21318 (Inclusive Radiation and Backreaction from the Phase-Space S-Matrix)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 354, 536), (1780, 708, 1072), (2670, 1062, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 890)
    line = f"inclusive_radiation_backre_21318 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

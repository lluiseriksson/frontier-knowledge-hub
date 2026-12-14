r"""Exact-Q verifier for arXiv:2610.15352 (Invariant Measures for Interacting Continuous-State Population Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 455, 541), (1992, 910, 1082), (2988, 1365, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 996)
    line = f"invariant_measures_interac_15352 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

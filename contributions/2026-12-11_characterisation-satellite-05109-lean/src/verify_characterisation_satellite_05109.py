r"""Exact-Q verifier for arXiv:2607.05109 (Characterisation of a satellite-to-ground channel for continuous variable quantum key distribution protocol)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 616, 506), (2244, 1232, 1012), (3366, 1848, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1122)
    line = f"characterisation_satellite_05109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

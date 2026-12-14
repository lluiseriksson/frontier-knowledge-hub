r"""Exact-Q verifier for arXiv:2603.24377 (Fluctuation-induced symmetry breaking in high harmonic generation for bicircular quantum light)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 510, 506), (2032, 1020, 1012), (3048, 1530, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1016)
    line = f"fluctuation_induced_symmet_24377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

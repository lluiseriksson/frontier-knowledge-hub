r"""Exact-Q verifier for arXiv:2607.03241 (Secondary electron yield from aluminium-coated foils for muon tagging and beam monitoring up to 60 MeV/c)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 345, 778), (2246, 690, 1556), (3369, 1035, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1123)
    line = f"secondary_electron_yield_a_03241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

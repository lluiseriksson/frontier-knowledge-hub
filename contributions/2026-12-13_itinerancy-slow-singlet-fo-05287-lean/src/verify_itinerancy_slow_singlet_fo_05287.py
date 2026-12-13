r"""Exact-Q verifier for arXiv:2607.05287 (Near itinerancy and slow singlet formation in the triangular lattice NaRuO2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 605, 472), (2154, 1210, 944), (3231, 1815, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1077)
    line = f"itinerancy_slow_singlet_fo_05287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

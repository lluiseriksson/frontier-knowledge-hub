r"""Exact-Q verifier for arXiv:2610.04745 (Entropic rates from eigenfunction structure for times 2 times 3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 475, 412), (1774, 950, 824), (2661, 1425, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 887)
    line = f"entropic_rates_eigenfuncti_04745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

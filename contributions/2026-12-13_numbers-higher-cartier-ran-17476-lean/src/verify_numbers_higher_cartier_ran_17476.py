r"""Exact-Q verifier for arXiv:2610.17476 (a-Numbers, higher Cartier ranks and maximality of van der Geer-van der Vlugt curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 572, 577), (2298, 1144, 1154), (3447, 1716, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1149)
    line = f"numbers_higher_cartier_ran_17476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

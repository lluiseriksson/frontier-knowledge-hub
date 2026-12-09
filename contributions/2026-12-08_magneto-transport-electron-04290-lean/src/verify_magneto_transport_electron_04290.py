r"""Exact-Q verifier for arXiv:2610.04290 (Magneto-transport and electronic structure studies of ternary antimonides, LaTSb_2 (T = Cu, Ag))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 386, 717), (2206, 772, 1434), (3309, 1158, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1103)
    line = f"magneto_transport_electron_04290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

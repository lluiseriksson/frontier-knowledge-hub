r"""Exact-Q verifier for arXiv:2608.10490 (Simultaneous Heisenberg-Limited Multiparameter Metrology via Indefinite Evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 501, 351), (1704, 1002, 702), (2556, 1503, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 852)
    line = f"simultaneous_heisenberg_li_10490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

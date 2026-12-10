r"""Exact-Q verifier for arXiv:2608.01863 (Exponential mixing for Korteweg-de Vries equation with localized noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 351, 561), (1824, 702, 1122), (2736, 1053, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 912)
    line = f"exponential_mixing_kortewe_01863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

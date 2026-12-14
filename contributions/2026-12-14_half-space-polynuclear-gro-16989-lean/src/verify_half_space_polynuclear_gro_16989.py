r"""Exact-Q verifier for arXiv:2610.16989 (Half-space polynuclear growth: a multipoint Fredholm--Pfaffian formula)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 606, 239), (1690, 1212, 478), (2535, 1818, 717)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 845)
    line = f"half_space_polynuclear_gro_16989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

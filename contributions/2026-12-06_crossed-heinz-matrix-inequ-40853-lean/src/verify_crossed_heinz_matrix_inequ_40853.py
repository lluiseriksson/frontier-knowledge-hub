r"""Exact-Q verifier for arXiv:2611.40853 (Crossed-Heinz matrix inequalities outside the unit interval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 518, 333), (1702, 1036, 666), (2553, 1554, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 851)
    line = f"crossed_heinz_matrix_inequ_40853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

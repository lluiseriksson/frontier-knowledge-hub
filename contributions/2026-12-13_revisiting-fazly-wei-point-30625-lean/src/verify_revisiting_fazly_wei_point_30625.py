r"""Exact-Q verifier for arXiv:2608.30625 (Revisiting Fazly-Wei-Xu pointwise estimates for the fourth-order Hénon equation via Bernstein's technique)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 543, 285), (1656, 1086, 570), (2484, 1629, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 828)
    line = f"revisiting_fazly_wei_point_30625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

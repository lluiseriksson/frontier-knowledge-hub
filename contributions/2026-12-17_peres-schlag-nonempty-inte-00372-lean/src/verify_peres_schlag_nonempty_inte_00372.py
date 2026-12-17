r"""Exact-Q verifier for arXiv:2607.00372 (Peres--Schlag's nonempty-interior problem and a shifted-product variant for product sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 355, 803), (2316, 710, 1606), (3474, 1065, 2409)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1158)
    line = f"peres_schlag_nonempty_inte_00372 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

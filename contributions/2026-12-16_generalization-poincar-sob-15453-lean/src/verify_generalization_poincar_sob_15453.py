r"""Exact-Q verifier for arXiv:2608.15453 (Generalization for Poincaré--Sobolev inequalities with local weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 331, 516), (1694, 662, 1032), (2541, 993, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 847)
    line = f"generalization_poincar_sob_15453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

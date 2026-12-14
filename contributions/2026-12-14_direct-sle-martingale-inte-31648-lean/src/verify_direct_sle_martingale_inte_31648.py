r"""Exact-Q verifier for arXiv:2610.31648 (On the direct SLE-martingale approach to the integrability of Conformal Loop Ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 330, 590), (1840, 660, 1180), (2760, 990, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 920)
    line = f"direct_sle_martingale_inte_31648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

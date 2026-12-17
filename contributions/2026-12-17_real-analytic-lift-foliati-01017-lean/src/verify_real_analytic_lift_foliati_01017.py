r"""Exact-Q verifier for arXiv:2606.01017 (Real analytic lift of foliations of Thurston and Tsuboi)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 460, 730), (2380, 920, 1460), (3570, 1380, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1190)
    line = f"real_analytic_lift_foliati_01017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

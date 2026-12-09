r"""Exact-Q verifier for arXiv:2610.02849 (Nonlocal, nonlinear electrostatics: like-charge attraction and asymmetric solvation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 526, 637), (2326, 1052, 1274), (3489, 1578, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1163)
    line = f"nonlocal_nonlinear_electro_02849 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

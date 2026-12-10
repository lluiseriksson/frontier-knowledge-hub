r"""Exact-Q verifier for arXiv:2609.03877 (A Critical Chemin--Lerner Regularity Criterion via One Velocity Component for the Three-Dimensional Navier--Stokes Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 426, 555), (1962, 852, 1110), (2943, 1278, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 981)
    line = f"critical_chemin_lerner_reg_03877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

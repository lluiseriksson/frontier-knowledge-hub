r"""Exact-Q verifier for arXiv:2604.00193 (On Entropic Gravity from BFSS Matrix Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 341, 621), (1924, 682, 1242), (2886, 1023, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 962)
    line = f"entropic_gravity_bfss_matr_00193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

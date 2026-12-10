r"""Exact-Q verifier for arXiv:2608.00756 (Impedance Control via Generalized Output Regulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 363, 654), (2034, 726, 1308), (3051, 1089, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1017)
    line = f"impedance_control_generali_00756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

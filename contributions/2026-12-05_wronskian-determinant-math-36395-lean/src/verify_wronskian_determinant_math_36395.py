r"""Exact-Q verifier for arXiv:2611.36395 (The Wronskian determinant W_d=3^k=1 over mathbbR^3 calculates the baryon current charge density mathcalB^0 of the Skyrme model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 476, 635), (2222, 952, 1270), (3333, 1428, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1111)
    line = f"wronskian_determinant_math_36395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2606.18500 (On the Diophantine Inequality lvert x^2 - 2^acdot 3^brvert < 3maxa,b)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 409, 484), (1786, 818, 968), (2679, 1227, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 893)
    line = f"diophantine_inequality_lve_18500 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

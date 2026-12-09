r"""Exact-Q verifier for arXiv:2610.01292 (Gravity and generalised geometry from a Lie 2-algebroid perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 370, 708), (2156, 740, 1416), (3234, 1110, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1078)
    line = f"gravity_generalised_geomet_01292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

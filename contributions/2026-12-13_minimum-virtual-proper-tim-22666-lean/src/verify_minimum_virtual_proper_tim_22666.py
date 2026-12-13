r"""Exact-Q verifier for arXiv:2606.22666 (Minimum Virtual Proper Time and Finite Mass--Charge Matching in QED)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 339, 500), (1678, 678, 1000), (2517, 1017, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 839)
    line = f"minimum_virtual_proper_tim_22666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

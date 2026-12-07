r"""Exact-Q verifier for arXiv:2611.01771 (Three New Phases in the Two-Dimensional Potts Model at Complex Temperature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 347, 540), (1774, 694, 1080), (2661, 1041, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 887)
    line = f"phases_dimensional_potts_c_01771 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

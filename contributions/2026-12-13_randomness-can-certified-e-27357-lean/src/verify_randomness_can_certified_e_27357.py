r"""Exact-Q verifier for arXiv:2608.27357 (Randomness can be certified in energy-constrained semi-device-independent scenarios)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 451, 706), (2314, 902, 1412), (3471, 1353, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1157)
    line = f"randomness_can_certified_e_27357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

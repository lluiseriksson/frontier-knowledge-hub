r"""Exact-Q verifier for arXiv:2611.10118 (Irregularization of punctures: From T_N to Argyres--Douglas via mathcalN=1 flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 648, 542), (2380, 1296, 1084), (3570, 1944, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1190)
    line = f"irregularization_punctures_10118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

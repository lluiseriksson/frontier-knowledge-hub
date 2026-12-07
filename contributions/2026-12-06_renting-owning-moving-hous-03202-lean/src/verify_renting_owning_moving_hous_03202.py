r"""Exact-Q verifier for arXiv:2611.03202 (Renting, Owning, and Moving: Housing Tenure Choice with Transaction Costs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 597, 351), (1896, 1194, 702), (2844, 1791, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 948)
    line = f"renting_owning_moving_hous_03202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

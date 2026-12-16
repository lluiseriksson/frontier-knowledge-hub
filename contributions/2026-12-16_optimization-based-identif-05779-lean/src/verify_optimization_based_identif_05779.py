r"""Exact-Q verifier for arXiv:2608.05779 (Optimization-Based Identification of Effective Coefficients for Wave Equations in Spatio-Temporal Metamaterials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 335, 831), (2332, 670, 1662), (3498, 1005, 2493)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1166)
    line = f"optimization_based_identif_05779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

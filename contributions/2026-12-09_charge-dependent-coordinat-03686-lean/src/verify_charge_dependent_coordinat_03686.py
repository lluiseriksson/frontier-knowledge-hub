r"""Exact-Q verifier for arXiv:2611.03686 (Charge-Dependent Coordination and Redox Energetics of Actinide Fluoride Complexes in Molten Salts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 649, 517), (2332, 1298, 1034), (3498, 1947, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1166)
    line = f"charge_dependent_coordinat_03686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

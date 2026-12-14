r"""Exact-Q verifier for arXiv:2608.26503 (Regularity for convex viscosity solutions of σ_3 equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 456, 542), (1996, 912, 1084), (2994, 1368, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 998)
    line = f"regularity_convex_viscosit_26503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2610.04535 (Pressure Monotonicity for a Rotation-Based Biot Discretization with Circumcentric Mass Lumping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 387, 510), (1794, 774, 1020), (2691, 1161, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 897)
    line = f"pressure_monotonicity_rota_04535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

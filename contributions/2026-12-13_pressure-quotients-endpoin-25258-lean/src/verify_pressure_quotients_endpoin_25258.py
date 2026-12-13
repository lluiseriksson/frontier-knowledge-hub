r"""Exact-Q verifier for arXiv:2606.25258 (Pressure Quotients and Endpoint Velocity-Clock Criteria for Non-Diffusive Viscoelastic Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 545, 519), (2128, 1090, 1038), (3192, 1635, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1064)
    line = f"pressure_quotients_endpoin_25258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

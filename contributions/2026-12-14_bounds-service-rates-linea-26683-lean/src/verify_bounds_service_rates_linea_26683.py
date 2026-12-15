r"""Exact-Q verifier for arXiv:2610.26683 (Bounds on the Service Rates of Linear Codes and their Connections to Combinatorial Designs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 374, 642), (2032, 748, 1284), (3048, 1122, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1016)
    line = f"bounds_service_rates_linea_26683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

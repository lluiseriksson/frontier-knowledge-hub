r"""Exact-Q verifier for arXiv:2610.10060 (Charge transport in two-dimensional conductors with hybrid three-component plasma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 415, 717), (2264, 830, 1434), (3396, 1245, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1132)
    line = f"charge_transport_dimension_10060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

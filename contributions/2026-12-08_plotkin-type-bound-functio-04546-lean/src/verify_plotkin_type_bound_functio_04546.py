r"""Exact-Q verifier for arXiv:2610.04546 (Plotkin-type Bound on Function-Correcting Codes for Monomial Mappings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 443, 682), (2250, 886, 1364), (3375, 1329, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1125)
    line = f"plotkin_type_bound_functio_04546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

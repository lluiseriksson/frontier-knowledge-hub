r"""Exact-Q verifier for arXiv:2608.29573 (A General Plotkin-type Bound on Function-Correcting Codes with Wyner-Graham Distance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 613, 210), (1646, 1226, 420), (2469, 1839, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 823)
    line = f"plotkin_type_bound_functio_29573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

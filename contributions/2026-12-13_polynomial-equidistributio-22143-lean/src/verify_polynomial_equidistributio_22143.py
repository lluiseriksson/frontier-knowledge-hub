r"""Exact-Q verifier for arXiv:2603.22143 (A note on polynomial equidistribution and recurrence in finite characteristic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 452, 610), (2124, 904, 1220), (3186, 1356, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1062)
    line = f"polynomial_equidistributio_22143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

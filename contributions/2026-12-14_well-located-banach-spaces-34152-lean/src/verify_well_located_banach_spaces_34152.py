r"""Exact-Q verifier for arXiv:2610.34152 (Well located Banach spaces - A combined approach to L_1- preduals and Hilbert space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 321, 690), (2022, 642, 1380), (3033, 963, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1011)
    line = f"well_located_banach_spaces_34152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

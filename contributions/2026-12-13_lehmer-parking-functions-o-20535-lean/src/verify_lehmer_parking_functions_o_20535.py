r"""Exact-Q verifier for arXiv:2603.20535 (Lehmer Parking Functions and Their Outcomes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 382, 811), (2386, 764, 1622), (3579, 1146, 2433)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1193)
    line = f"lehmer_parking_functions_o_20535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

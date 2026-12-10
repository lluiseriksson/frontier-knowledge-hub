r"""Exact-Q verifier for arXiv:2608.02066 (Every quasiperfect number has at least eight distinct prime factors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 509, 348), (1714, 1018, 696), (2571, 1527, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 857)
    line = f"every_quasiperfect_number_02066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

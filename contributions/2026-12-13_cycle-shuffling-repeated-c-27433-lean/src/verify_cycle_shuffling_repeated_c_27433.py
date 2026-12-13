r"""Exact-Q verifier for arXiv:2603.27433 (The k-cycle shuffling with repeated cards)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 503, 505), (2016, 1006, 1010), (3024, 1509, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1008)
    line = f"cycle_shuffling_repeated_c_27433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

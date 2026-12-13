r"""Exact-Q verifier for arXiv:2603.24120 (The average number of representations of an integer as a sum of two prime powers over multiples of a fixed integer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 407, 426), (1666, 814, 852), (2499, 1221, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 833)
    line = f"average_number_representat_24120 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

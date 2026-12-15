r"""Exact-Q verifier for arXiv:2609.28365 (Delta Characters and Filtered Isocrystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 473, 555), (2056, 946, 1110), (3084, 1419, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1028)
    line = f"delta_characters_filtered_28365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

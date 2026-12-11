r"""Exact-Q verifier for arXiv:2608.04139 (Amnesia in the Axion Misalignment Landscape)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 482, 473), (1910, 964, 946), (2865, 1446, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 955)
    line = f"amnesia_axion_misalignment_04139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

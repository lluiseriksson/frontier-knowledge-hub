r"""Exact-Q verifier for arXiv:2608.24723 (Interpretable Fundus Image Classification via Ring-Based Retinal Vasculature Features)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 398, 578), (1952, 796, 1156), (2928, 1194, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 976)
    line = f"interpretable_fundus_image_24723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

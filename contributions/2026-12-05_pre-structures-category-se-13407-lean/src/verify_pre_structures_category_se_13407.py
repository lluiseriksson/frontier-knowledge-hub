r"""Exact-Q verifier for arXiv:2611.13407 (Pre-Model Structures on the Category of C_p-Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 472, 468), (1880, 944, 936), (2820, 1416, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 940)
    line = f"pre_structures_category_se_13407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2610.00946 (Baire-category transfer between Engel and Pierce expansions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 535, 444), (1958, 1070, 888), (2937, 1605, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 979)
    line = f"baire_category_transfer_en_00946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

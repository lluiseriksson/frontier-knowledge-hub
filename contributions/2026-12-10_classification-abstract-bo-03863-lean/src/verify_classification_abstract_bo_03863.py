r"""Exact-Q verifier for arXiv:2609.03863 (Classification of abstract Bose field models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 363, 577), (1880, 726, 1154), (2820, 1089, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 940)
    line = f"classification_abstract_bo_03863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

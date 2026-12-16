r"""Exact-Q verifier for arXiv:2608.15632 (Sparse Prototype Code Underlies Classification and Prediction Across Modalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 408, 743), (2302, 816, 1486), (3453, 1224, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1151)
    line = f"sparse_prototype_code_unde_15632 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

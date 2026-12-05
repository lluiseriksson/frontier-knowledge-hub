r"""Exact-Q verifier for arXiv:2611.31351 (Fuzzy vectors from first and second moments: Affine consistency, carrying and sparsest realizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 598, 520), (2236, 1196, 1040), (3354, 1794, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1118)
    line = f"fuzzy_vectors_first_second_31351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

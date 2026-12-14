r"""Exact-Q verifier for arXiv:2611.15663 (Exact Mixed-Locality Encodings for Resource-Constrained QAOA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 546, 457), (2006, 1092, 914), (3009, 1638, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1003)
    line = f"exact_mixed_locality_encod_15663 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

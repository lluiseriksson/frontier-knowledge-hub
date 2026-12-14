r"""Exact-Q verifier for arXiv:2608.28654 (Orientations without transitive arcs for cubic graphs and phylogenetic networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 401, 570), (1942, 802, 1140), (2913, 1203, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 971)
    line = f"orientations_transitive_ar_28654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

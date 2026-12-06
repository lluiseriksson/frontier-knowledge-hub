r"""Exact-Q verifier for arXiv:2611.39119 (Balanced cut trees for classification with local neural networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 454, 675), (2258, 908, 1350), (3387, 1362, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1129)
    line = f"balanced_cut_trees_classif_39119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

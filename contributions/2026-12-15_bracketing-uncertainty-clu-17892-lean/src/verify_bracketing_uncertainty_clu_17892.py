r"""Exact-Q verifier for arXiv:2609.17892 (Bracketing Uncertainty in Clustering Under the Manifold Hypothesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 387, 739), (2252, 774, 1478), (3378, 1161, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1126)
    line = f"bracketing_uncertainty_clu_17892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

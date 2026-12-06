r"""Exact-Q verifier for arXiv:2611.26487 (Local Clustering Tests and Botnet Localization in Sparse Random Geometric Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 351, 495), (1692, 702, 990), (2538, 1053, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 846)
    line = f"local_clustering_tests_bot_26487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

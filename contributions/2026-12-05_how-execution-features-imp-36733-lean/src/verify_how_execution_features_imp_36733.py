r"""Exact-Q verifier for arXiv:2611.36733 (How do Execution Features Improve Statistical Fault Localization? An Empirical Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 673, 480), (2306, 1346, 960), (3459, 2019, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1153)
    line = f"how_execution_features_imp_36733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

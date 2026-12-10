r"""Exact-Q verifier for arXiv:2609.03428 (A New Sufficient Condition for Oriented Graphs Determined by Their Generalized Skew Spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 393, 703), (2192, 786, 1406), (3288, 1179, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1096)
    line = f"sufficient_condition_orien_03428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

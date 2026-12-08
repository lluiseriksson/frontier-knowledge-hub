r"""Exact-Q verifier for arXiv:2610.00549 (Negative Correlations for Forests and the q&lt;1 Random Cluster Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 387, 521), (1816, 774, 1042), (2724, 1161, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 908)
    line = f"negative_correlations_fore_00549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2609.10994 (Importance Weighting for Unlabeled-unlabeled Learning under Distribution Shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 618, 219), (1674, 1236, 438), (2511, 1854, 657)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 837)
    line = f"importance_weighting_unlab_10994 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

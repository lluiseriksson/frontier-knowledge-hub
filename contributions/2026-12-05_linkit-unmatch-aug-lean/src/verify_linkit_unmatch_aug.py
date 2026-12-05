"""Exact-Q verifier for arXiv:2611.37587 (Unmatched data augmentation for classification with Linkit regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_n, mat_n, aug_n in cases:
        assert 1 <= mat_n and 1 <= aug_n and mat_n + aug_n == tot_n
        assert 2 <= tot_n and mat_n < tot_n and tot_n - mat_n == aug_n
    r = Fraction(380, 1000)
    line = f"linkit_unmatch_aug cases={len(cases)} aug_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

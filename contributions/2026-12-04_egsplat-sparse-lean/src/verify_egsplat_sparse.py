"""Exact-Q verifier for arXiv:2612.05541 (EGSplat multiview evidence-guided sparse-view 3DGS pairwise view-pair count)."""
import hashlib
from fractions import Fraction

def main():
    # n sparse views generate n*(n-1)/2 multiview stereo evidence pairs
    cases = [(3, 3), (4, 6), (6, 15), (8, 28)]
    for n_v, pairs in cases:
        assert 2 * pairs == n_v * (n_v - 1)
    r = Fraction(15, 6)
    line = f"egsplat_sparse cases={len(cases)} pairs_per_v6={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

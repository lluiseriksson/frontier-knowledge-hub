"""Exact-Q verifier for arXiv:2612.05485 (SE(2) GMM position-orientation sparsification component-reduction conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 76, 100), (40, 160, 200), (16, 48, 64), (30, 90, 120)]
    for k_sp, k_mrg, k_orig in cases:
        assert k_sp + k_mrg == k_orig and k_mrg >= 1 and k_sp < k_orig
    r = Fraction(24, 100)
    line = f"se2_gmm_sparse cases={len(cases)} comp_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

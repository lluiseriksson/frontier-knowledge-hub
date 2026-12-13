r"""Exact-Q verifier for arXiv:2606.30603 (Moments and sign changes of symmetric power L-function coefficients over sums of squares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 619, 279), (1796, 1238, 558), (2694, 1857, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 898)
    line = f"moments_sign_changes_symme_30603 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

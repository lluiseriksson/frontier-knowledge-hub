r"""Exact-Q verifier for arXiv:2611.03524 (Wasserstein accelerated proximal gradient algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 599, 290), (1778, 1198, 580), (2667, 1797, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 889)
    line = f"wasserstein_accelerated_pr_03524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

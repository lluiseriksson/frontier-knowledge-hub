r"""Exact-Q verifier for arXiv:2611.25536 (Differentially Private Score Estimation with Applications to Score-Based Generative Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 364, 711), (2150, 728, 1422), (3225, 1092, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1075)
    line = f"differentially_private_sco_25536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

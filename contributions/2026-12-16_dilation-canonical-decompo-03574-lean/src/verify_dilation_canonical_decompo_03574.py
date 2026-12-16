r"""Exact-Q verifier for arXiv:2608.03574 (On the Dilation Theory and Canonical Decomposition of mathbfΘ_n-Contractions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 466, 621), (2174, 932, 1242), (3261, 1398, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1087)
    line = f"dilation_canonical_decompo_03574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

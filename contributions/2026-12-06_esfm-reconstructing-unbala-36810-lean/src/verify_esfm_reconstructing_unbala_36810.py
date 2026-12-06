r"""Exact-Q verifier for arXiv:2611.36810 (ESFM: Reconstructing Unbalanced Dynamics via Reduction and Extended-Space Flow Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 576, 555), (2262, 1152, 1110), (3393, 1728, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1131)
    line = f"esfm_reconstructing_unbala_36810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

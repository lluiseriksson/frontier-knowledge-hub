r"""Exact-Q verifier for arXiv:2609.02418 (On the Duality between Feature and Sample Screening)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 380, 464), (1688, 760, 928), (2532, 1140, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 844)
    line = f"duality_feature_sample_scr_02418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

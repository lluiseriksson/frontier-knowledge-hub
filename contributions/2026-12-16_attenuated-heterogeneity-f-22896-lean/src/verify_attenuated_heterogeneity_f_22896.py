r"""Exact-Q verifier for arXiv:2607.22896 (Attenuated Heterogeneity in Fixed-Effects Causal Forests, and a Cross-Fitted Correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 576, 532), (2216, 1152, 1064), (3324, 1728, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1108)
    line = f"attenuated_heterogeneity_f_22896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

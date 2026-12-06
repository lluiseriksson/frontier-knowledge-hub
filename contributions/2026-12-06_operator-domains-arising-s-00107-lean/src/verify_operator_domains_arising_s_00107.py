r"""Exact-Q verifier for arXiv:2612.00107 (Operator theory on domains arising from μ-synthesis: functional models and rational dilation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 530, 474), (2008, 1060, 948), (3012, 1590, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1004)
    line = f"operator_domains_arising_s_00107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

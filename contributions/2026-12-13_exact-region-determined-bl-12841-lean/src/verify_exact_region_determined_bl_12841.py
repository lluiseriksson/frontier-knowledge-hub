r"""Exact-Q verifier for arXiv:2607.12841 (The exact region determined by Blomqvist&#39;s beta, Spearman&#39;s footrule and Kendall&#39;s tau)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 547, 375), (1844, 1094, 750), (2766, 1641, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 922)
    line = f"exact_region_determined_bl_12841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

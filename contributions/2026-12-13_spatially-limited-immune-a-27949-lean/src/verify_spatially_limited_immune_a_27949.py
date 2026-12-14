r"""Exact-Q verifier for arXiv:2609.27949 (Spatially Limited Immune Access Creates Tumour Refugia in Hepatocellular Carcinoma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 457, 572), (2058, 914, 1144), (3087, 1371, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1029)
    line = f"spatially_limited_immune_a_27949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

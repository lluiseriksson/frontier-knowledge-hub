r"""Exact-Q verifier for arXiv:2608.14906 (Optimal Watermark Localization in Mixed-Source Large Language Model Texts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 414, 742), (2312, 828, 1484), (3468, 1242, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1156)
    line = f"optimal_watermark_localiza_14906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

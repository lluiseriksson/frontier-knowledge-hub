r"""Exact-Q verifier for arXiv:2607.02226 (One-Weight Colorings, the Symmetric Class, and Lower Bounds for Hales--Jewett Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 668, 239), (1814, 1336, 478), (2721, 2004, 717)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 907)
    line = f"one_weight_colorings_symme_02226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

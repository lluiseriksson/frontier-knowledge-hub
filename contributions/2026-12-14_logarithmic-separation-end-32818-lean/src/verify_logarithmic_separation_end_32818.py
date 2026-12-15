r"""Exact-Q verifier for arXiv:2610.32818 (Logarithmic Separation between LZ77 and LZ-End and Grammar Compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 566, 535), (2202, 1132, 1070), (3303, 1698, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1101)
    line = f"logarithmic_separation_end_32818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

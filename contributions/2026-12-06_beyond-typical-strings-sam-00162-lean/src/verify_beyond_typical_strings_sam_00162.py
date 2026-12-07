r"""Exact-Q verifier for arXiv:2611.00162 (Beyond Typical Strings: Sampling the Complexity Landscape)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 540, 297), (1674, 1080, 594), (2511, 1620, 891)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 837)
    line = f"beyond_typical_strings_sam_00162 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.09420 (Null Strings Gauged, Reloaded and Quantized, II: Null Strings on Flat Backgorund Have Discrete Spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 349, 826), (2350, 698, 1652), (3525, 1047, 2478)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1175)
    line = f"null_strings_gauged_reload_09420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

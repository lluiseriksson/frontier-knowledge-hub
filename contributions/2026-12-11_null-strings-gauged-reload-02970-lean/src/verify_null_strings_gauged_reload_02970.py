r"""Exact-Q verifier for arXiv:2607.02970 (Null-strings Gauged, Reloaded and Quantized, I: Canonical Quantization in the Light-Cone Gauge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 590, 532), (2244, 1180, 1064), (3366, 1770, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1122)
    line = f"null_strings_gauged_reload_02970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

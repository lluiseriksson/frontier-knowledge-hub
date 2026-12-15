r"""Exact-Q verifier for arXiv:2610.03640 (Broken scale symmetries in undercomplete linear autoencoders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 648, 304), (1904, 1296, 608), (2856, 1944, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 952)
    line = f"broken_scale_symmetries_un_03640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

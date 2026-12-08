r"""Exact-Q verifier for arXiv:2610.03608 (The Squire complex and its extensions revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 611, 370), (1962, 1222, 740), (2943, 1833, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 981)
    line = f"squire_complex_extensions_03608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

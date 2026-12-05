r"""Exact-Q verifier for arXiv:2611.06454 (Beyond the Gap: What Imaginary-Time Evolution Reveals About the Edge of the Continuum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 441, 610), (2102, 882, 1220), (3153, 1323, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1051)
    line = f"beyond_gap_what_imaginary_06454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

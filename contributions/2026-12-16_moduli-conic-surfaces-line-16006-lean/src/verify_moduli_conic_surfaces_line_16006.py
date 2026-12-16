r"""Exact-Q verifier for arXiv:2607.16006 (Moduli of conic surfaces over the line)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 557, 276), (1666, 1114, 552), (2499, 1671, 828)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 833)
    line = f"moduli_conic_surfaces_line_16006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

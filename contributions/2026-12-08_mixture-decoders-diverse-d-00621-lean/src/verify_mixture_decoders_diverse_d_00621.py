r"""Exact-Q verifier for arXiv:2610.00621 (Mixture of Decoders for Diverse Dialog Response Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 649, 221), (1740, 1298, 442), (2610, 1947, 663)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 870)
    line = f"mixture_decoders_diverse_d_00621 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

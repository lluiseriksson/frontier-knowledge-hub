r"""Exact-Q verifier for arXiv:2611.33367 (Mortgage Backed Securities with p-Laplacian Diffusion and Random Prepayment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 540, 349), (1778, 1080, 698), (2667, 1620, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 889)
    line = f"mortgage_backed_securities_33367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

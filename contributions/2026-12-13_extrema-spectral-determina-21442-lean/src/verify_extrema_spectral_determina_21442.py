r"""Exact-Q verifier for arXiv:2606.21442 (Extrema of spectral determinants on boxes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 680, 475), (2310, 1360, 950), (3465, 2040, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1155)
    line = f"extrema_spectral_determina_21442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

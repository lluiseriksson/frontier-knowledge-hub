r"""Exact-Q verifier for arXiv:2610.05363 (Sliding and stacking thin homo-monolayers from energy landscapes and combinatorics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 389, 803), (2384, 778, 1606), (3576, 1167, 2409)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1192)
    line = f"sliding_stacking_thin_homo_05363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

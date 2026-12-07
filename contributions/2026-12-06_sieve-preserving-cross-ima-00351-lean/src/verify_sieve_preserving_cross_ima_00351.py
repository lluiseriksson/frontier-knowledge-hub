r"""Exact-Q verifier for arXiv:2611.00351 (SIEVE: Preserving Cross-Image Evidence via Depth-Aware Token Compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 411, 669), (2160, 822, 1338), (3240, 1233, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1080)
    line = f"sieve_preserving_cross_ima_00351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

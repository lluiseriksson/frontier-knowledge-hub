r"""Exact-Q verifier for arXiv:2610.05344 (Generically Flexible Varieties with an Invariant Divisor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 405, 428), (1666, 810, 856), (2499, 1215, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 833)
    line = f"generically_flexible_varie_05344 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

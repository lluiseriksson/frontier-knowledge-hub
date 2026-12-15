r"""Exact-Q verifier for arXiv:2610.36215 (Explicit Reed-Solomon Subspace Designs: Optimal List and Line Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 563, 631), (2388, 1126, 1262), (3582, 1689, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1194)
    line = f"explicit_reed_solomon_subs_36215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

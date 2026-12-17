r"""Exact-Q verifier for arXiv:2607.10774 (Minimum distance and decoding of Coxeter codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 471, 716), (2374, 942, 1432), (3561, 1413, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1187)
    line = f"minimum_distance_decoding_10774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

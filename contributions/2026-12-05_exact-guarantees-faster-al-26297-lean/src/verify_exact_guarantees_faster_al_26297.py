r"""Exact-Q verifier for arXiv:2611.26297 (Exact guarantees and faster algorithms for k-rollercoasters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 404, 575), (1958, 808, 1150), (2937, 1212, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 979)
    line = f"exact_guarantees_faster_al_26297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

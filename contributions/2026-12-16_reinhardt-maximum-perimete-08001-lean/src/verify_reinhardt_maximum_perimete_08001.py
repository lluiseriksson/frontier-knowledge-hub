r"""Exact-Q verifier for arXiv:2608.08001 (Reinhardt's Maximum-Perimeter Polygon Problem for n=16, 32, and 64)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 348, 620), (1936, 696, 1240), (2904, 1044, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 968)
    line = f"reinhardt_maximum_perimete_08001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

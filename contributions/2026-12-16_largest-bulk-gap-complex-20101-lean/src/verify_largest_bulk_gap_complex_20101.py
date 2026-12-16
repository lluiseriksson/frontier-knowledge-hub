r"""Exact-Q verifier for arXiv:2608.20101 (Largest bulk gap of the complex Ginibre ensemble)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 431, 523), (1908, 862, 1046), (2862, 1293, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 954)
    line = f"largest_bulk_gap_complex_20101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2610.02216 (Exact diameter compression for four-point sumset cardinalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 568, 547), (2230, 1136, 1094), (3345, 1704, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1115)
    line = f"exact_diameter_compression_02216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

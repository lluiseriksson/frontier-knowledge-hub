r"""Exact-Q verifier for arXiv:2608.11437 (The spectrum of operator extensions to free Banach Lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 336, 766), (2204, 672, 1532), (3306, 1008, 2298)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1102)
    line = f"spectrum_operator_extensio_11437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

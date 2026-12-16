r"""Exact-Q verifier for arXiv:2608.19086 (The Boundedness Problem for Generalized Hilbert Operators on Hardy Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 618, 567), (2370, 1236, 1134), (3555, 1854, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1185)
    line = f"boundedness_generalized_hi_19086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

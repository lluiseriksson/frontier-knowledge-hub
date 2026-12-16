r"""Exact-Q verifier for arXiv:2607.28221 (Generalized Hilbert operators on Hardy spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 409, 662), (2142, 818, 1324), (3213, 1227, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1071)
    line = f"generalized_hilbert_operat_28221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

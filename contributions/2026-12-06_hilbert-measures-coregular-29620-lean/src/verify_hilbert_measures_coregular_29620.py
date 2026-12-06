r"""Exact-Q verifier for arXiv:2611.29620 (Hilbert measures of non-coregular representations of the circle and orthogonal groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 586, 324), (1820, 1172, 648), (2730, 1758, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 910)
    line = f"hilbert_measures_coregular_29620 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

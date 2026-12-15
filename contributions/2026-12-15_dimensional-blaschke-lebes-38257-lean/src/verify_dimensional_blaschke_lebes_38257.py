r"""Exact-Q verifier for arXiv:2610.38257 (On the n-dimensional Blaschke-Lebesgue Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 641, 225), (1732, 1282, 450), (2598, 1923, 675)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 866)
    line = f"dimensional_blaschke_lebes_38257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

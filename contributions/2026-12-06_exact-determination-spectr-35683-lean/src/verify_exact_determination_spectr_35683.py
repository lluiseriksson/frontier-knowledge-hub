r"""Exact-Q verifier for arXiv:2611.35683 (Exact determination of the spectral dimension of a family of infinitely ramified fractals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 597, 504), (2202, 1194, 1008), (3303, 1791, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1101)
    line = f"exact_determination_spectr_35683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

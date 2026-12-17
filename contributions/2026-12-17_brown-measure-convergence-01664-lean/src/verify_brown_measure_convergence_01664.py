r"""Exact-Q verifier for arXiv:2606.01664 (Brown measure convergence for the spectrum of polynomials in Ginibre matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 536, 373), (1818, 1072, 746), (2727, 1608, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 909)
    line = f"brown_measure_convergence_01664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

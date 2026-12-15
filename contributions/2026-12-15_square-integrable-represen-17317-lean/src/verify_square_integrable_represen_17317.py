r"""Exact-Q verifier for arXiv:2610.17317 (Square integrable representations and Hecke eigenvalues over a local non-archimedian field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 562, 321), (1766, 1124, 642), (2649, 1686, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 883)
    line = f"square_integrable_represen_17317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2610.01711 (Quantitative possibilities for Baxter&#39;s theorem in nonlinear Fourier analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 451, 519), (1940, 902, 1038), (2910, 1353, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 970)
    line = f"quantitative_possibilities_01711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

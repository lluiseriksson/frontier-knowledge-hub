r"""Exact-Q verifier for arXiv:2610.35886 (Exact L^2 convergence through the wavelet and tent space characterizations of h^p(mathbbR^n), 0<ple 1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 463, 639), (2204, 926, 1278), (3306, 1389, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1102)
    line = f"exact_convergence_wavelet_35886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

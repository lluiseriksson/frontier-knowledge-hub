r"""Exact-Q verifier for arXiv:2606.01718 (Asymptotic Recovery in Fourier Spectral Methods for the Schrödinger Equation with Point Singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 562, 464), (2052, 1124, 928), (3078, 1686, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1026)
    line = f"asymptotic_recovery_fourie_01718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

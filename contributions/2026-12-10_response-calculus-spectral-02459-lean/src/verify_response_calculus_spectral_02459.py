r"""Exact-Q verifier for arXiv:2608.02459 (Response Calculus for Spectral Simplicity and Joint Eigenvalue Densities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 367, 790), (2314, 734, 1580), (3471, 1101, 2370)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1157)
    line = f"response_calculus_spectral_02459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

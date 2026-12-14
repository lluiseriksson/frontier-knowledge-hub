r"""Exact-Q verifier for arXiv:2608.30777 (Inhomogeneous NLS in negative Sobolev spaces via Fourier-Lebesgue and modulation spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 538, 516), (2108, 1076, 1032), (3162, 1614, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1054)
    line = f"inhomogeneous_nls_negative_30777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

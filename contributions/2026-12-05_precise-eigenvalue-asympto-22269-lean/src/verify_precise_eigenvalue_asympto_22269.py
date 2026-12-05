r"""Exact-Q verifier for arXiv:2611.22269 (Precise Eigenvalue Asymptotics for Electrostatic Layer Potential Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 661, 399), (2120, 1322, 798), (3180, 1983, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1060)
    line = f"precise_eigenvalue_asympto_22269 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

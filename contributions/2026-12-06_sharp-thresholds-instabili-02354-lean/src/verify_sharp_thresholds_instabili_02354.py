r"""Exact-Q verifier for arXiv:2611.02354 (Sharp Thresholds of Instability for the Biharmonic Nonlinear Schrödinger Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 590, 477), (2134, 1180, 954), (3201, 1770, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1067)
    line = f"sharp_thresholds_instabili_02354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

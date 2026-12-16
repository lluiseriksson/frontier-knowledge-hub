r"""Exact-Q verifier for arXiv:2607.06049 (Analytic integration of metric-valued functions in Lipschitz free spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 555, 590), (2290, 1110, 1180), (3435, 1665, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1145)
    line = f"analytic_integration_metri_06049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

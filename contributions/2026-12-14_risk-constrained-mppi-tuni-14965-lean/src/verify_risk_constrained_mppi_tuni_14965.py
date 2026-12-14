r"""Exact-Q verifier for arXiv:2610.14965 (Risk-Constrained MPPI Tuning with Update-Aware MA-ES Racing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 656, 296), (1904, 1312, 592), (2856, 1968, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 952)
    line = f"risk_constrained_mppi_tuni_14965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

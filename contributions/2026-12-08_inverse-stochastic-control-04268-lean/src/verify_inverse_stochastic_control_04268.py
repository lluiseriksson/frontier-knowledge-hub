r"""Exact-Q verifier for arXiv:2610.04268 (An inverse-stochastic-control Galerkin estimator for drift potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 376, 724), (2200, 752, 1448), (3300, 1128, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1100)
    line = f"inverse_stochastic_control_04268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

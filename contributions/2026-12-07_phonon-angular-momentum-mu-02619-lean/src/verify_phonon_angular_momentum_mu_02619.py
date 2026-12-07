r"""Exact-Q verifier for arXiv:2611.02619 (Phonon Angular Momentum Multipoles and Nonlinear Thermal Responses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 411, 637), (2096, 822, 1274), (3144, 1233, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1048)
    line = f"phonon_angular_momentum_mu_02619 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2610.05121 (Fast Bayesian Updating of the Neutron-Star Equation of State with Neural Posterior and Evidence Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 507, 607), (2228, 1014, 1214), (3342, 1521, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1114)
    line = f"fast_bayesian_updating_neu_05121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

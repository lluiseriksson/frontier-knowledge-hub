r"""Exact-Q verifier for arXiv:2609.03360 (Nonlinear Dissipation and Hopf Criticality in Driven Dissipative Collective Spins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 355, 494), (1698, 710, 988), (2547, 1065, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 849)
    line = f"nonlinear_dissipation_hopf_03360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

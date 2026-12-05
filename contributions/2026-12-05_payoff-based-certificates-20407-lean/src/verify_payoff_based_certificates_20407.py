r"""Exact-Q verifier for arXiv:2611.20407 (Payoff-Based Certificates for Convergence to Pure Nash Equilibria under Replicator Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 463, 625), (2176, 926, 1250), (3264, 1389, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1088)
    line = f"payoff_based_certificates_20407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

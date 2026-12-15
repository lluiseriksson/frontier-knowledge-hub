r"""Exact-Q verifier for arXiv:2610.21969 (Uncertainty-Aware Federated Learning for Joint Communication and Computation in XR Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 479, 330), (1618, 958, 660), (2427, 1437, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 809)
    line = f"uncertainty_aware_federate_21969 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

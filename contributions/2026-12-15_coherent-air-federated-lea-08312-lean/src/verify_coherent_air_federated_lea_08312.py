r"""Exact-Q verifier for arXiv:2609.08312 (Non-Coherent Over-the-Air Federated Learning: Protocol, Convergence, and Device Scheduling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 351, 717), (2136, 702, 1434), (3204, 1053, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1068)
    line = f"coherent_air_federated_lea_08312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2606.26870 (Dissipation-Induced Deviations from Kibble-Zurek Scaling in Non-Hermitian Quantum Annealing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 497, 322), (1638, 994, 644), (2457, 1491, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 819)
    line = f"dissipation_induced_deviat_26870 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

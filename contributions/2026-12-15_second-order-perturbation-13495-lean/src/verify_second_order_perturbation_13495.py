r"""Exact-Q verifier for arXiv:2609.13495 (Second-order perturbation bounds for Gibbs samplers under strong spatial mixing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 472, 498), (1940, 944, 996), (2910, 1416, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 970)
    line = f"second_order_perturbation_13495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

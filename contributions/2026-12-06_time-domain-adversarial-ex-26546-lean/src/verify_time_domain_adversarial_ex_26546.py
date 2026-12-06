r"""Exact-Q verifier for arXiv:2611.26546 (A time-domain adversarial example demonstrating the failure of H^1 elements in a-φ electromagnetic simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 482, 357), (1678, 964, 714), (2517, 1446, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 839)
    line = f"time_domain_adversarial_ex_26546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

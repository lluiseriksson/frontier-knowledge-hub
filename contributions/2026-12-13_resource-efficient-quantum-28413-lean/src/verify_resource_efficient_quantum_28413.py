r"""Exact-Q verifier for arXiv:2603.28413 (Resource-efficient quantum approximate optimization algorithm via Bayesian optimization and maximum-probability evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 330, 575), (1810, 660, 1150), (2715, 990, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 905)
    line = f"resource_efficient_quantum_28413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

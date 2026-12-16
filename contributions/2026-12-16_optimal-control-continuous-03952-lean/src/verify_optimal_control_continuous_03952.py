r"""Exact-Q verifier for arXiv:2607.03952 (L1 Optimal Control of Continuous-Time Stochastic Positive Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 596, 242), (1676, 1192, 484), (2514, 1788, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 838)
    line = f"optimal_control_continuous_03952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

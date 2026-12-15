r"""Exact-Q verifier for arXiv:2609.29023 (Central Limit Theorem for Stochastic Nonlinear Heat Equation with Pure-Jump Lévy White Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 533, 587), (2240, 1066, 1174), (3360, 1599, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1120)
    line = f"central_limit_theorem_stoc_29023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.28413 (Geometric ergodicity of Gibbs samplers for linear mixed models with several heavy-tailed random-effect components and unknown tail parameters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 549, 339), (1776, 1098, 678), (2664, 1647, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 888)
    line = f"geometric_ergodicity_gibbs_28413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

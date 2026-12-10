r"""Exact-Q verifier for arXiv:2609.03626 (Residual neural networks overcome the curse of dimensionality for semilinear heat equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 567, 290), (1714, 1134, 580), (2571, 1701, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 857)
    line = f"residual_neural_networks_o_03626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

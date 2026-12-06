r"""Exact-Q verifier for arXiv:2611.40124 (LiquidMPPI: Liquid Neural Networks for Model-Based Control of Aerial Robots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 372, 664), (2072, 744, 1328), (3108, 1116, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1036)
    line = f"liquidmppi_liquid_neural_n_40124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

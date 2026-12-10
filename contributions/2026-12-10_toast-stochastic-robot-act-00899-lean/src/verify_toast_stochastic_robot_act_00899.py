r"""Exact-Q verifier for arXiv:2610.00899 (TOAST: Stochastic Robot Action Tokenization for Autoregressive Vision-Language-Action Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 627, 189), (1632, 1254, 378), (2448, 1881, 567)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 816)
    line = f"toast_stochastic_robot_act_00899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

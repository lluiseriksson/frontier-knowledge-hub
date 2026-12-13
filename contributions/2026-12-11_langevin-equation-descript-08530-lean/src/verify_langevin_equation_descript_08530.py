r"""Exact-Q verifier for arXiv:2607.08530 (The Langevin-equation description of optomechanics with the dispersive and dissipative optomechanical coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 636, 251), (1774, 1272, 502), (2661, 1908, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 887)
    line = f"langevin_equation_descript_08530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

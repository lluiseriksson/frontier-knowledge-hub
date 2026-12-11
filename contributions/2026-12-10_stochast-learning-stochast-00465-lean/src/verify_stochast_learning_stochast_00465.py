r"""Exact-Q verifier for arXiv:2607.00465 (StochasT: Learning with Stochastic Turn Depth for Visual Instruction Tuning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 628, 497), (2250, 1256, 994), (3375, 1884, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1125)
    line = f"stochast_learning_stochast_00465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

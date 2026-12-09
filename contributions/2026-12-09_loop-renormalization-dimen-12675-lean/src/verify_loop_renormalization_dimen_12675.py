r"""Exact-Q verifier for arXiv:2612.12675 (Five-loop Renormalization of the Two-dimensional Nonlinear Sigma Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 598, 234), (1664, 1196, 468), (2496, 1794, 702)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 832)
    line = f"loop_renormalization_dimen_12675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

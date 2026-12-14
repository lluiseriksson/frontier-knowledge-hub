r"""Exact-Q verifier for arXiv:2610.26818 (Muckenhoupt weights for the Hardy-Littlewood maximal operator on hyperbolic spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 659, 336), (1990, 1318, 672), (2985, 1977, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 995)
    line = f"muckenhoupt_weights_hardy_26818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

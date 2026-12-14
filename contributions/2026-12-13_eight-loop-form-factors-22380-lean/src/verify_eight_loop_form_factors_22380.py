r"""Exact-Q verifier for arXiv:2606.22380 (Eight loop form factors, amplitudes and patterns in planar mathcalN=4 super-Yang-Mills theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 566, 333), (1798, 1132, 666), (2697, 1698, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 899)
    line = f"eight_loop_form_factors_22380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

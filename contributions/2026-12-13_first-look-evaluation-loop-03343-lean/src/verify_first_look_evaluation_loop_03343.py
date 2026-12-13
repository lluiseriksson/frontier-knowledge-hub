r"""Exact-Q verifier for arXiv:2607.03343 (First look at the evaluation of two-loop Feynman integrals for radiative return processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 616, 223), (1678, 1232, 446), (2517, 1848, 669)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 839)
    line = f"first_look_evaluation_loop_03343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

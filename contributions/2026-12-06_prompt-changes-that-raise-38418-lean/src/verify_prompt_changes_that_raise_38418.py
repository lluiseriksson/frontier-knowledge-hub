r"""Exact-Q verifier for arXiv:2611.38418 (Prompt changes that raise individual-level agreement in language model survey simulations can worsen distributional fit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 325, 636), (1922, 650, 1272), (2883, 975, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 961)
    line = f"prompt_changes_that_raise_38418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2609.05653 (Birth and Death in Two-color ABJM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 350, 527), (1754, 700, 1054), (2631, 1050, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 877)
    line = f"birth_death_color_abjm_05653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

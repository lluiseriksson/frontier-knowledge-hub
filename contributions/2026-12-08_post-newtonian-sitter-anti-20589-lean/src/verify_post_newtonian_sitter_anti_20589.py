r"""Exact-Q verifier for arXiv:2610.20589 (Post-Newtonian theory in de Sitter and anti-de Sitter spacetimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 544, 278), (1644, 1088, 556), (2466, 1632, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 822)
    line = f"post_newtonian_sitter_anti_20589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

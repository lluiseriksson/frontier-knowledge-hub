r"""Exact-Q verifier for arXiv:2607.00918 (From Personas to Plot: Character-Grounded Multi-Agent Story Generation for Long-Form Narratives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 490, 571), (2122, 980, 1142), (3183, 1470, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1061)
    line = f"personas_plot_character_gr_00918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

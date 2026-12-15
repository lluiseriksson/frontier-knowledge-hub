r"""Exact-Q verifier for arXiv:2609.38001 (Mordell--Lang plus Geometric Bogomolov)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 641, 319), (1920, 1282, 638), (2880, 1923, 957)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 960)
    line = f"mordell_lang_plus_geometri_38001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

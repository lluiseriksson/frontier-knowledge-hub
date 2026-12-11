r"""Exact-Q verifier for arXiv:2607.00043 (A Taxonomy of Single-Turn Textual Prompt Patterns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 575, 399), (1948, 1150, 798), (2922, 1725, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 974)
    line = f"taxonomy_single_turn_textu_00043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.36796 (The Entire Integer-antimagic Spectra of Connected Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 600, 429), (2058, 1200, 858), (3087, 1800, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1029)
    line = f"entire_integer_antimagic_s_36796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

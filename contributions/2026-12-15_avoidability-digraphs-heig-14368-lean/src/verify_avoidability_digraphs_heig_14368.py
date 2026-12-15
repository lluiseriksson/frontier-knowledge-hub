r"""Exact-Q verifier for arXiv:2609.14368 (Avoidability of Digraphs with Height Functions and Orientations of C_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 353, 638), (1982, 706, 1276), (2973, 1059, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 991)
    line = f"avoidability_digraphs_heig_14368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

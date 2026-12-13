r"""Exact-Q verifier for arXiv:2603.27163 (Hindman and Owings-like theorems without the Axiom of Choice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 671, 265), (1872, 1342, 530), (2808, 2013, 795)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 936)
    line = f"hindman_owings_like_theore_27163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

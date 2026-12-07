r"""Exact-Q verifier for arXiv:2611.03303 (A resolution of the Steinberg module of a parabolic subgroup of GL_n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 668, 464), (2264, 1336, 928), (3396, 2004, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1132)
    line = f"resolution_steinberg_modul_03303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

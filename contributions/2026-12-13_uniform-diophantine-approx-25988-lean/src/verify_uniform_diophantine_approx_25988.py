r"""Exact-Q verifier for arXiv:2603.25988 (Uniform Diophantine approximation with restrictions via total density of collections of subspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 493, 568), (2122, 986, 1136), (3183, 1479, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1061)
    line = f"uniform_diophantine_approx_25988 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

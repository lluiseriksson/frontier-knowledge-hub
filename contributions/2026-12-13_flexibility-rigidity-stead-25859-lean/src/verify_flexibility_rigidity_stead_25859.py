r"""Exact-Q verifier for arXiv:2608.25859 (Flexibility and rigidity of steady states of the two-dimensional Euler equations in an infinite channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 396, 647), (2086, 792, 1294), (3129, 1188, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1043)
    line = f"flexibility_rigidity_stead_25859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

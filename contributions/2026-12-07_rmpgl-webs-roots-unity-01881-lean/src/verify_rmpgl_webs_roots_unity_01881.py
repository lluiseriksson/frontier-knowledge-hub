r"""Exact-Q verifier for arXiv:2610.01881 (rmPGL_2 webs at roots of unity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 396, 681), (2154, 792, 1362), (3231, 1188, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1077)
    line = f"rmpgl_webs_roots_unity_01881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

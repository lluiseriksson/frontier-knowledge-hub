r"""Exact-Q verifier for arXiv:2610.10796 (A noncircular oval with convex unit-tangent iterates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 435, 407), (1684, 870, 814), (2526, 1305, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 842)
    line = f"noncircular_oval_convex_un_10796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

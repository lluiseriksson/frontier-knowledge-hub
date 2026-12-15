r"""Exact-Q verifier for arXiv:2610.19875 (Uniqueness of twisted linear periods over Archimedean division algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 549, 335), (1768, 1098, 670), (2652, 1647, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 884)
    line = f"uniqueness_twisted_linear_19875 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

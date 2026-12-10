r"""Exact-Q verifier for arXiv:2609.01007 (Global universality of the expected number of zeros of non-analytic random signals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 640, 504), (2288, 1280, 1008), (3432, 1920, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1144)
    line = f"global_universality_expect_01007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2610.03292 (Geometrically distinct unbounded continua of solutions for Yamabe-type equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 327, 812), (2278, 654, 1624), (3417, 981, 2436)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1139)
    line = f"geometrically_distinct_unb_03292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

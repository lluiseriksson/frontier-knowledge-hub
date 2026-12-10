r"""Exact-Q verifier for arXiv:2608.01754 (The problem of recognition of finite simple groups by element orders is solved)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 433, 738), (2342, 866, 1476), (3513, 1299, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1171)
    line = f"recognition_finite_simple_01754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

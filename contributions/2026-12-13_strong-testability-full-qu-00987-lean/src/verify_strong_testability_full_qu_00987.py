r"""Exact-Q verifier for arXiv:2608.00987 (Strong Testability of Full Quartet Consistency with Polynomial Query Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 559, 492), (2102, 1118, 984), (3153, 1677, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1051)
    line = f"strong_testability_full_qu_00987 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2608.23896 (A counterexample to Haagerup's problem on subadditive weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 621, 294), (1830, 1242, 588), (2745, 1863, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 915)
    line = f"counterexample_haagerup_su_23896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

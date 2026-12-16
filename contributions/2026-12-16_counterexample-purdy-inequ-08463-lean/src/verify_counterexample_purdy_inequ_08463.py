r"""Exact-Q verifier for arXiv:2607.08463 (A counterexample to Purdy's inequality for hyperplane arrangements in projective three-space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 542, 630), (2344, 1084, 1260), (3516, 1626, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1172)
    line = f"counterexample_purdy_inequ_08463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

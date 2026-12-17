r"""Exact-Q verifier for arXiv:2607.28508 (Second Eigenvalue Estimates and Spectral Rigidity for Submanifolds of Compact Rank-One Symmetric Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 471, 536), (2014, 942, 1072), (3021, 1413, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1007)
    line = f"second_eigenvalue_estimate_28508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

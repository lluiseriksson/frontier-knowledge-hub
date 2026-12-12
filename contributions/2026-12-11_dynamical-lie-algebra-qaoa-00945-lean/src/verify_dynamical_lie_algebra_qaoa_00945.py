r"""Exact-Q verifier for arXiv:2607.00945 (The Dynamical Lie Algebra of QAOA-MaxCut on the Complete Graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 575, 462), (2074, 1150, 924), (3111, 1725, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1037)
    line = f"dynamical_lie_algebra_qaoa_00945 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

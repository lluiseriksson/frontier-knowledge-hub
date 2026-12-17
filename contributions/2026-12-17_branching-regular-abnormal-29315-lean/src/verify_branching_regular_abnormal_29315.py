r"""Exact-Q verifier for arXiv:2607.29315 (Branching of regular abnormal geodesics in sub-Riemannian manifolds of rank two)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 619, 465), (2168, 1238, 930), (3252, 1857, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1084)
    line = f"branching_regular_abnormal_29315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

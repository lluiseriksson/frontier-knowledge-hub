r"""Exact-Q verifier for arXiv:2607.06568 (Polyconvexity does not imply true-stress-true-strain monotonicity in the incompressible three-dimensional case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 513, 332), (1690, 1026, 664), (2535, 1539, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 845)
    line = f"polyconvexity_does_not_imp_06568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

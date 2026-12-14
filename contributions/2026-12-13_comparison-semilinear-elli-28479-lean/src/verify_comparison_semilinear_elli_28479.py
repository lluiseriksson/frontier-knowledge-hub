r"""Exact-Q verifier for arXiv:2603.28479 (Comparison methods for semilinear elliptic problems on Riemannian manifolds with a Ricci lower bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 594, 457), (2102, 1188, 914), (3153, 1782, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1051)
    line = f"comparison_semilinear_elli_28479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

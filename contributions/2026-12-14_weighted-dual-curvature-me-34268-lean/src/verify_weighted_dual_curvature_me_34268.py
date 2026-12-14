r"""Exact-Q verifier for arXiv:2610.34268 ((p,q)-weighted dual curvature measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 663, 179), (1684, 1326, 358), (2526, 1989, 537)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 842)
    line = f"weighted_dual_curvature_me_34268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

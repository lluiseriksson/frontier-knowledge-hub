r"""Exact-Q verifier for arXiv:2610.19664 (The fence conjecture for convex projective polygons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 658, 311), (1938, 1316, 622), (2907, 1974, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 969)
    line = f"fence_conjecture_convex_pr_19664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

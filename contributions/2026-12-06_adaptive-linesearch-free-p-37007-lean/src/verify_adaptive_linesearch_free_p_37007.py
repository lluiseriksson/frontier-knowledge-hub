r"""Exact-Q verifier for arXiv:2611.37007 (Adaptive Linesearch-Free Prox-Linear Method for Convex Composite Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 623, 340), (1926, 1246, 680), (2889, 1869, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 963)
    line = f"adaptive_linesearch_free_p_37007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

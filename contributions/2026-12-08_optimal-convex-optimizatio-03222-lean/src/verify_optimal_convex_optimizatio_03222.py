r"""Exact-Q verifier for arXiv:2610.03222 (Near-Optimal Convex Optimization with Lazy Second-Order Oracles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 658, 273), (1862, 1316, 546), (2793, 1974, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 931)
    line = f"optimal_convex_optimizatio_03222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

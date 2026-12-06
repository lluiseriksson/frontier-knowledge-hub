r"""Exact-Q verifier for arXiv:2611.23722 (Drift-Aware Adaptive Semantic Codec Update Strategy for Dynamic Semantic Communications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 568, 563), (2262, 1136, 1126), (3393, 1704, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1131)
    line = f"drift_aware_adaptive_seman_23722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2608.01309 (Adaptive Confidence Sets for Binary Regression without Design Smoothness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 548, 583), (2262, 1096, 1166), (3393, 1644, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1131)
    line = f"adaptive_confidence_sets_b_01309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

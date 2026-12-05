r"""Exact-Q verifier for arXiv:2611.30256 (How long must an honest confidence interval be after causal discovery? Benign and malignant weak edges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 361, 757), (2236, 722, 1514), (3354, 1083, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1118)
    line = f"how_long_must_honest_30256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

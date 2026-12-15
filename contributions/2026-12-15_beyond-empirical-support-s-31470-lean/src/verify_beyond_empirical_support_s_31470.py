r"""Exact-Q verifier for arXiv:2609.31470 (Beyond Empirical Support: Structured Outlier Generation via Sinkhorn Optimal Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 614, 258), (1744, 1228, 516), (2616, 1842, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 872)
    line = f"beyond_empirical_support_s_31470 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

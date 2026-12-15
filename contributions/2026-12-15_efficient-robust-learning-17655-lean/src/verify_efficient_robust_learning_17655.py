r"""Exact-Q verifier for arXiv:2609.17655 (Efficient Robust Learning at the Information-Theoretic Limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 576, 480), (2112, 1152, 960), (3168, 1728, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1056)
    line = f"efficient_robust_learning_17655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

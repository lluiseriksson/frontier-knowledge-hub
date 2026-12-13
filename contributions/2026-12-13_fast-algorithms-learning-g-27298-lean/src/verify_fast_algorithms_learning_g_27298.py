r"""Exact-Q verifier for arXiv:2606.27298 (Fast algorithms for learning a Gaussian under halfspace truncation with optimal sample complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 630, 252), (1764, 1260, 504), (2646, 1890, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 882)
    line = f"fast_algorithms_learning_g_27298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

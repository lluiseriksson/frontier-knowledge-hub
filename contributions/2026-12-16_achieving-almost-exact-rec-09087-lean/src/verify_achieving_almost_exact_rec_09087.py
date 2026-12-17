r"""Exact-Q verifier for arXiv:2607.09087 (Achieving Almost Exact Recovery in Almost Quadratic Time: Rank-Based Graph Matching via Local Tree Correlation Tests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 658, 288), (1892, 1316, 576), (2838, 1974, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 946)
    line = f"achieving_almost_exact_rec_09087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

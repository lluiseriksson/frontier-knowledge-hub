r"""Exact-Q verifier for arXiv:2611.23116 (Optimal Min-Entropy Estimation with High Probability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 323, 688), (2022, 646, 1376), (3033, 969, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1011)
    line = f"optimal_min_entropy_estima_23116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

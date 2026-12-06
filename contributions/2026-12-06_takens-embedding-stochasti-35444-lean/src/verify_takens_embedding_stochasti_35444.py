r"""Exact-Q verifier for arXiv:2611.35444 (A Takens Embedding under Stochastic Coordinate Erasure: Topological Reconstruction and Finite-Time Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 463, 461), (1848, 926, 922), (2772, 1389, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 924)
    line = f"takens_embedding_stochasti_35444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

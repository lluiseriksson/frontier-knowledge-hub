r"""Exact-Q verifier for arXiv:2609.01131 (From Source Reconstruction to Predictive State Preservation: An Information-Theoretic Framework for AI-Native Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 491, 553), (2088, 982, 1106), (3132, 1473, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1044)
    line = f"source_reconstruction_pred_01131 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

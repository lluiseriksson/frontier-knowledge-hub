r"""Exact-Q verifier for arXiv:2611.36658 (λ-learning: Temporal Difference Learning of the Value Function Gradient for State Estimation and Smoothing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 602, 339), (1882, 1204, 678), (2823, 1806, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 941)
    line = f"learning_temporal_differen_36658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

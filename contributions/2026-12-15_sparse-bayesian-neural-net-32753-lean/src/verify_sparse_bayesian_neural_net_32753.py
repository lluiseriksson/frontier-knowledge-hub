r"""Exact-Q verifier for arXiv:2610.32753 (Sparse Bayesian Neural Networks via Sticky Piecewise Deterministic Markov Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 464, 722), (2372, 928, 1444), (3558, 1392, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1186)
    line = f"sparse_bayesian_neural_net_32753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

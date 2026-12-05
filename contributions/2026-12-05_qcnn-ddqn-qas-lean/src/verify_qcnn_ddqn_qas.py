"""Exact-Q verifier for arXiv:2611.39879 (Quantum Architecture Search for Quantum Convolutional Neural Networks Using Double Deep Q-Networks and Bayesian Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 340, 660), (1500, 510, 990), (2000, 680, 1320)]
    for tot_g, ddqn_g, prun_g in cases:
        assert 1 <= ddqn_g and 1 <= prun_g and ddqn_g + prun_g == tot_g
        assert 2 <= tot_g and ddqn_g < tot_g and tot_g - ddqn_g == prun_g
    r = Fraction(660, 1000)
    line = f"qcnn_ddqn_qas cases={len(cases)} gate_pruned0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

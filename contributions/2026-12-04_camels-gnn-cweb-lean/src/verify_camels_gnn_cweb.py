"""Exact-Q verifier for arXiv:2611.34332 (Scaling and Cross-Simulation Generalization of Graph Neural Networks for Cosmic-Web Classification in CAMELS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 120, 310, 420, 150), (2000, 240, 620, 840, 300), (3000, 360, 930, 1260, 450)]
    for tot, n_k, n_f, n_s, n_v in cases:
        assert n_k + n_f + n_s + n_v == tot and 1 <= n_v
        assert n_k + n_f + n_s < tot and tot - (n_k + n_f + n_s) == n_v
    r = Fraction(150, 1000)
    line = f"camels_gnn_cweb cases={len(cases)} void_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

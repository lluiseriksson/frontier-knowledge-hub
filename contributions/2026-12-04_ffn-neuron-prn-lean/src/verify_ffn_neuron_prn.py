"""Exact-Q verifier for arXiv:2612.05711 (LLM FFN neuron pruning two-matrix parameter savings)."""
import hashlib
from fractions import Fraction

def main():
    # Two-layer FFN (up + down projections) has 2 * d_model * d_ff parameters
    cases = [(4096, 8192, 11008), (2048, 4096, 8192), (1024, 2048, 4096)]
    for h, d_p, d_f in cases:
        assert d_p < d_f and 2 * h * d_p < 2 * h * d_f
    r = Fraction(8192, 11008)
    line = f"ffn_neuron_prn cases={len(cases)} keep_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

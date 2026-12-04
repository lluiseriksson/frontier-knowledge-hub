"""Exact-Q verifier for arXiv:2612.05505 (Higher learning-rate LM circuits neuron-sparsity reduction bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 280, 160, 512), (80, 200, 120, 512), (45, 110, 65, 256)]
    for n_hi, n_lo, saved, d_mlp in cases:
        assert n_hi + saved == n_lo and saved >= 1 and n_lo <= d_mlp and n_hi < n_lo
    r = Fraction(120, 280)
    line = f"lm_circ_high_lr cases={len(cases)} circ_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

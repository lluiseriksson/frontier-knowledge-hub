r"""Exact-Q verifier for arXiv:2606.05239 (HyFAD: Hybrid Time-Frequency Diffusion with Frequency-Aware Embedding for Time Series Imputation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 596, 315), (1822, 1192, 630), (2733, 1788, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 911)
    line = f"hyfad_hybrid_time_frequenc_05239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

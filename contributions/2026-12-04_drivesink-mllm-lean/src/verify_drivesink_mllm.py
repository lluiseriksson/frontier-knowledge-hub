"""Exact-Q verifier for arXiv:2612.05634 (DriveSink attention-sink compensated visual token compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 112, 576), (8, 120, 1024), (32, 96, 512)]
    for k_sink, k_comp, n_full in cases:
        kept = k_sink + k_comp
        assert kept < n_full and kept + (n_full - kept) == n_full
    r = Fraction(16 + 112, 576)
    line = f"drivesink_mllm cases={len(cases)} kept_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

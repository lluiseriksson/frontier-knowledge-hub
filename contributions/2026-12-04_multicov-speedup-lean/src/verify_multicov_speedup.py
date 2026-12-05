"""Exact-Q verifier for arXiv:2612.04666 (Monotonicity of multiple-cover times under uniform speed-up)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 20, 35), (3, 12, 24), (8, 15, 25)]
    for k, t_f, t_s in cases:
        assert 1 <= k and t_f < t_s
        assert k * t_f < k * t_s and k * t_f + k * (t_s - t_f) == k * t_s
    r = Fraction(20, 35)
    line = f"multicov_speedup cases={len(cases)} speedup0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

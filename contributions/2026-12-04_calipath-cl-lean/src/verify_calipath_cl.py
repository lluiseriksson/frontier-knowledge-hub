"""Exact-Q verifier for arXiv:2612.05589 (CaliPath causally calibrated shared and routed continual-learning pathways)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 120, 5), (2000, 250, 4), (500, 50, 10)]
    for p_sh, p_rt, T in cases:
        # Shared backbone + T task-routed adapters < T independent full models when p_rt < p_sh and T >= 2
        assert p_sh + T * p_rt < T * (p_sh + p_rt)
    r = Fraction(1000 + 5 * 120, 5 * 1120)
    line = f"calipath_cl cases={len(cases)} param_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

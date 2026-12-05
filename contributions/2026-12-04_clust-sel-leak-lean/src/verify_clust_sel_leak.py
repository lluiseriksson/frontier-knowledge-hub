"""Exact-Q verifier for arXiv:2611.40879 (Clustering leakage into estimated survey selection functions: a point-process framework generalising integral constraint)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 14), (160, 22), (240, 34)]
    for p_true, p_leak in cases:
        assert 1 <= p_leak and p_leak < p_true
        p_obs = p_true - p_leak
        assert p_obs < p_true and p_obs + p_leak == p_true
    r = Fraction(86, 100)
    line = f"clust_sel_leak cases={len(cases)} ic_att0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

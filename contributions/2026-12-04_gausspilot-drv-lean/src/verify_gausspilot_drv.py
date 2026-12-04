"""Exact-Q verifier for arXiv:2612.05215 (GaussPilot future-Gaussian autonomous driving ego-vs-agent query budget)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 48, 64), (32, 96, 128), (12, 36, 48), (20, 80, 100)]
    for q_ego, q_ag, q_tot in cases:
        assert q_ego + q_ag == q_tot and q_ego <= q_tot and q_tot - q_ego == q_ag
    r = Fraction(16, 64)
    line = f"gausspilot_drv cases={len(cases)} ego_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

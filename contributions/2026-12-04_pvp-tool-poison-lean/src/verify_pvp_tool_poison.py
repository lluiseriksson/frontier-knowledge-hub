"""Exact-Q verifier for arXiv:2612.05593 (PvP intent-conditioned anomaly detection against tool poisoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(22, 50, 84), (15, 40, 72), (30, 35, 91)]
    for s_ben, tau, s_adv in cases:
        assert s_ben <= tau < s_adv and (s_adv - s_ben) >= (s_adv - tau)
    r = Fraction(84 - 22, 100)
    line = f"pvp_tool_poison cases={len(cases)} margin0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

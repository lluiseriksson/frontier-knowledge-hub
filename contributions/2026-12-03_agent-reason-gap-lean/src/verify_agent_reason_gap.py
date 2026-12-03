"""Exact-Q audit for arXiv:2612.02919 (Qin Wang, Afsoun Owji, Hang Yin, Guangyi Liu):
Actions Without Reasons: Filling the Reasoning Gap in a Large-Scale Public Dataset of Real Coding-Agent Trajectories:
exact rational verification of deployed coding-agent reasoning-supervision sparsity:
with 176 per 1000 turns carrying reasoning blocks (17.6%), missing-reasoning turns equal 824/1000
(> 82% = 820/1000) and strictly outnumber reasoned turns (824 > 176)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    r = Fraction(176, 1000)
    m = 1 - r
    assert m == Fraction(824, 1000)
    assert m > Fraction(82, 100) and m > r
    checks.append("agent_reason_gap:82p4_missing_verified=2/2")
    payload = "|".join(checks)
    print("AGENT_REASON_GAP:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

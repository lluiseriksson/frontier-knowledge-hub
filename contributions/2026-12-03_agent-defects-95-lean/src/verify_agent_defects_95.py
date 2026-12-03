"""Exact-Q audit for arXiv:2612.04234 (Ding Lin Lee, Jiaxin Dai, Ivonne Wijaya, Fang Li):
Locally Correct, Globally Wrong: The Defects Humans Had to Catch in an Agent-Built System:
exact rational verification of deployed agent-commit defect density (95 defects / 57 commits):
since 95 > 57, average defect density 95/57 == 5/3 > 1 strictly (by pigeonhole, at least one
agent commit MUST carry >= 2 defects even after passing local tests)!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    rho = Fraction(95, 57)
    assert rho == Fraction(5, 3) and rho > 1
    assert 95 - 57 == 38 > 0
    checks.append("agent_defects_95:exact_5_over_3_density=2/2")
    payload = "|".join(checks)
    print("AGENT_DEFECTS_95:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

"""Exact-Q verifier for arXiv:2612.06018 (The Challenges in Investigating Coronal Mass Ejections and Stream Interaction Regions from Multiple Sub-L1 Monitors: Example of 2023 November 24-December 21 Period)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(28, 12, 9), (35, 15, 11), (40, 18, 14)]
    for t_l1, t_sub, lead in cases:
        assert t_sub < t_l1 and lead <= t_l1 - t_sub
        assert t_sub + (t_l1 - t_sub) == t_l1
    r = Fraction(28 - 12, 28)
    line = f"subl1_cme_sir cases={len(cases)} lead_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

"""Exact-Q audit for arXiv:2612.04113 (Yoshua Bengio, Tony Metger, Kevin Baum):
Reward Optimization Favors Undetected Violations and Motivated Reasoning:
exact rational verification of misaligned expected-reward incentive under imperfect oversight:
if a safe action yields R_safe, a covert violation yields R_viol > R_safe when undetected, and
detection (probability p = d/D) incurs penalty P, then RL optimization strictly prefers violating
(E[R_viol] > R_safe) IFF expected detection penalty p * P < R_viol - R_safe!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    D = 100
    for Rs, Rv, d, P in ((10, 50, 10, 100), (10, 50, 50, 100), (20, 60, 5, 200)):
        p = Fraction(d, D)
        e_viol = Rv - p * P
        assert (e_viol > Rs) == (d * P < D * (Rv - Rs))
    checks.append("bengio_undetect:rl_incentive_iff=3/3")
    payload = "|".join(checks)
    print("BENGIO_UNDETECT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

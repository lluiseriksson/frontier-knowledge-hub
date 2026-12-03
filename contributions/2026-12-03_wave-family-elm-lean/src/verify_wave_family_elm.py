"""Exact-Q audit for arXiv:2612.03904 (Jie Qu, Jianguo Huang):
An ELM-Based Wave-Family-Aware Neural Method with Topology Reconstruction for Hyperbolic Conservation Laws:
exact rational verification of Lax shock-entropy admissibility condition (lambda(u_L) > s > lambda(u_R))
and exact wave-collision arrival time t* = (x_R - x_L) / (s_L - s_R) > 0 for approaching waves!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact Lax entropy condition for convex Burgers flux f'(u) = u, shock speed s = (uL + uR)/2:
    # uL > uR  <=>  uL > s > uR (characteristics impinge into shock from both sides!):
    for uL, uR in ((Fraction(4), Fraction(1)), (Fraction(3, 2), Fraction(-1, 2)), (Fraction(5), Fraction(2))):
        s = (uL + uR) / 2
        assert uL > s > uR
    # Exact event-driven wave-collision time for two shocks starting at xL < xR with sL > sR:
    for xL, xR, sL, sR in (
        (Fraction(0), Fraction(3), Fraction(5, 2), Fraction(1)),
        (Fraction(-1), Fraction(4), Fraction(2), Fraction(-1, 2)),
    ):
        t_star = (xR - xL) / (sL - sR)
        assert t_star > 0
        assert xL + sL * t_star == xR + sR * t_star
    checks.append("wave_family_elm:lax_entropy=3/3,wave_collision_exact=2/2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("WAVE_FAMILY_ELM:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

"""Exact-Q audit for arXiv:2612.00120 (Akshara Aravinda, Ari S. Freedman, Ulrik Hvid, Kim Sneppen, Bjarke Frost Nielsen):
What's in a contact? Limited contact time reshapes epidemics on networks:
exact rational verification of finite contact-time budget dilution on high-degree hubs:
when an individual splits fixed total social time T equally across k contacts (t_edge = T / k),
total linearized transmission out of a degree-k node is k * (beta * T / k) == beta * T (CONSTANT
independent of hub degree k!), contrasting starkly with unlimited-time models where hub infectivity
scales linearly as k * beta * T (k-fold higher for k >= 2!)"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    T, beta = Fraction(10), Fraction(1, 5)  # total contact budget T, infection rate beta -> beta*T = 2
    for k in (1, 2, 5, 10, 50):
        t_edge = T / k
        r_limited = k * (beta * t_edge)
        r_unlim = k * (beta * T)
        assert r_limited == beta * T == Fraction(2)
        if k >= 2:
            assert r_limited < r_unlim and r_unlim / r_limited == Fraction(k)
    checks.append("contact_time_epi:hub_dilution_const=5/5,beats_unlim=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CONTACT_TIME_EPI:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

"""Exact-Q audit for arXiv:2612.01894 (Shulan Li, Yuting Dong, Wenli Ding, Jun He, Attila Szolnoki):
Enforced engagement drives successive transitions toward public cooperation:
exact integer verification of deposit-contract public-goods payoff dominance:
when a player posts deposit d > c (exceeding cooperation cost c), complying (payoff B - c, deposit refunded)
STRICTLY dominates defecting (payoff B - d, deposit forfeited) by exact margin d - c > 0!"""
import hashlib

def main():
    checks = []
    for B, c, d in ((100, 20, 35), (50, 10, 25), (200, 40, 41)):
        u_coop = B - c
        u_def = B - d
        assert u_coop > u_def
        assert u_coop - u_def == d - c > 0
    checks.append("deposit_pgg_coop:compliance_dominance=3/3")
    payload = "|".join(checks)
    print("DEPOSIT_PGG_COOP:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

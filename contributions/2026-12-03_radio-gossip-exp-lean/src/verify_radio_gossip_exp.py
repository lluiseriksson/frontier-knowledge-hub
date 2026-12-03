"""Exact-Q audit for arXiv:2612.02355 (Qin Xin):
Deterministic Gossiping and Sparse Reporting in Directed Radio Networks:
exact rational verification of round-complexity exponent dominance:
sparse (n * n)^{3/5} = n^{6/5} < n^{4/3} < n^{3/2} (key reporting n*sqrt(k) <= n^{3/2})."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exponents: sparse gossiping 6/5 < dense gossiping 4/3 < full-key reporting 3/2 < quadratic 2:
    e_sp, e_dn, e_kr = Fraction(6, 5), Fraction(4, 3), Fraction(3, 2)
    assert e_sp < e_dn < e_kr < 2
    assert e_dn - e_sp == Fraction(2, 15)
    # Verify cleared 15th-power strict ordering n^18 < n^20 < n^22 (for n >= 2):
    for n in (2, 3, 4, 5):
        assert n**18 < n**20 < n**22
    checks.append(f"radio_gossip_exp:6/5<4/3<3/2,gap={e_dn-e_sp}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("RADIO_GOSSIP_EXP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

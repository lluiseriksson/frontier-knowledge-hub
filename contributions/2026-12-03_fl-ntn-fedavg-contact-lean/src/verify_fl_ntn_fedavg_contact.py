"""Exact-Q audit for arXiv:2612.02161 (Ons Aouedi, Zheng Lin, Nguyen Van Thieu et al.):
Federated Learning Meets Non-Terrestrial Networks (FL-NTN):
exact FedAvg weighted-average hull invariance across LEO/HAPS/ground tiers
and contact-window round-budget feasibility bound."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 3-tier FL-NTN FedAvg weights (LEO, HAPS, Ground) summing to 1
    p = [Fraction(2, 9), Fraction(3, 9), Fraction(4, 9)]
    w = [Fraction(11, 4), Fraction(7, 2), Fraction(19, 8)]
    assert sum(p) == 1
    w_bar = sum(pi * wi for pi, wi in zip(p, w))
    assert min(w) <= w_bar <= max(w)
    assert w_bar == Fraction(204, 72) == Fraction(17, 6)
    # LEO orbital contact window T_c = 600s, round time T_r = 75s -> 8 complete rounds, 0 surplus
    T_c, T_r, K = 600, 75, 8
    assert K * T_r <= T_c
    checks.append(f"fl_ntn_fedavg={w_bar},contact_rounds={K}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FL_NTN_FEDAVG_CONTACT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

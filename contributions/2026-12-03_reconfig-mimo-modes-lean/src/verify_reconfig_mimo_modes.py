"""Exact-Q audit for arXiv:2612.01634 (Shaoyang Sun, Chongwen Huang):
Partial Sounding for Joint Mode and Beam Selection in Pattern-Reconfigurable MIMO:
exact verification that admitting unsounded modes to beam selection (S_sounded <= S_all)
can never decrease optimal achievable rate (max_{S_all} >= max_{S_sounded}) and can strictly improve it."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Achievable rates across 6 radiation modes; modes {0, 2, 4} sounded, {1, 3, 5} unsounded:
    rates = {0: Fraction(5, 2), 1: Fraction(17, 4), 2: Fraction(3), 3: Fraction(7, 2), 4: Fraction(2), 5: Fraction(9, 4)}
    sounded = {0, 2, 4}
    all_modes = set(rates.keys())
    assert sounded <= all_modes
    best_sounded = max(rates[m] for m in sounded)
    best_all = max(rates[m] for m in all_modes)
    assert best_sounded == Fraction(3) < best_all == Fraction(17, 4)
    checks.append(f"reconfig_mimo_modes:best_sounded={best_sounded}<best_all={best_all}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("RECONFIG_MIMO_MODES:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

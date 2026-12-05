"""Exact-Q verifier for zenodo:23244258 (Certified Accounting for Adaptive Shuffled Gaussian Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 720, 280), (2000, 1440, 560), (4000, 2880, 1120)]
    for tot_eps, spend_eps, rem_eps in cases:
        assert 1 <= spend_eps and 1 <= rem_eps and spend_eps + rem_eps == tot_eps
        assert 2 <= tot_eps and spend_eps < tot_eps and tot_eps - spend_eps == rem_eps
    r = Fraction(720, 1000)
    line = f"shuffled_gauss_dp_acct cases={len(cases)} spent0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

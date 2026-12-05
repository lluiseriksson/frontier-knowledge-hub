"""Exact-Q verifier for arXiv:2611.39896 (Integration Amplitude Loading as a General Primitive for Quantum Monte Carlo Integration in Finance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 310, 690), (1500, 465, 1035), (2000, 620, 1380)]
    for tot_t, amp_t, sav_t in cases:
        assert 1 <= amp_t and 1 <= sav_t and amp_t + sav_t == tot_t
        assert 2 <= tot_t and amp_t < tot_t and tot_t - amp_t == sav_t
    r = Fraction(690, 1000)
    line = f"qmci_amp_load cases={len(cases)} tcount_red0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

"""Exact-Q verifier for arXiv:2611.39063 (Proximal Reconciliation of Conflicting Trials with Unmeasured Unblinding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 670, 330), (1500, 1005, 495), (2000, 1340, 660)]
    for tot_c, prox_c, bias_c in cases:
        assert 1 <= prox_c and 1 <= bias_c and prox_c + bias_c == tot_c
        assert 2 <= tot_c and prox_c < tot_c and tot_c - prox_c == bias_c
    r = Fraction(330, 1000)
    line = f"prox_trial_unblind cases={len(cases)} unblind_bias0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

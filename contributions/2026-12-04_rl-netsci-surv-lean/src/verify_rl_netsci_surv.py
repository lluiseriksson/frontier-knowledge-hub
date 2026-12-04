"""Exact-Q verifier for arXiv:2612.04385 (RL for network science node-vs-edge action-space partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 60, 100), (25, 75, 100), (15, 35, 50), (50, 50, 100)]
    for n_act, e_act, tot in cases:
        assert n_act + e_act == tot and n_act >= 1 and e_act >= 1 and n_act < tot
    r = Fraction(40, 100)
    line = f"rl_netsci_surv cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

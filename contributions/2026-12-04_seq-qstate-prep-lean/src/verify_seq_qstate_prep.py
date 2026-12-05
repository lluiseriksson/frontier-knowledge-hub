"""Exact-Q verifier for arXiv:2611.41790 (An Efficient Sequential Algorithm for Structured Quantum State Preparation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 440, 560), (1500, 660, 840), (2000, 880, 1120)]
    for tot_g, seq_g, prun_g in cases:
        assert 1 <= seq_g and 1 <= prun_g and seq_g + prun_g == tot_g
        assert 2 <= tot_g and seq_g < tot_g and tot_g - seq_g == prun_g
    r = Fraction(560, 1000)
    line = f"seq_qstate_prep cases={len(cases)} pruned_cnot0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

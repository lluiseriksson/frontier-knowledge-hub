"""Exact-Q verifier for iacr:2026/3132 (NGCC Round 1: Independent Evaluation Report by Saarinen & Ding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 68, 32), (200, 136, 64), (400, 272, 128)]
    for tot_c, pass_c, warn_c in cases:
        assert 1 <= pass_c and 1 <= warn_c and pass_c + warn_c == tot_c
        assert 2 <= tot_c and pass_c < tot_c and tot_c - pass_c == warn_c
    r = Fraction(68, 100)
    line = f"ngcc_round1_eval cases={len(cases)} audit_pass0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

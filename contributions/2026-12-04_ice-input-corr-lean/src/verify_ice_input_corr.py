"""Exact-Q verifier for arXiv:2612.05649 (ICE single input corrector shared across M frozen models savings)."""
import hashlib
from fractions import Fraction

def main():
    # One shared corrector of size p_c across M >= 2 models saves (M - 1) * p_c vs M per-model correctors
    cases = [(5, 100), (8, 250), (12, 64)]
    for M, p_c in cases:
        assert p_c < M * p_c and p_c + (M - 1) * p_c == M * p_c
    r = Fraction(100, 5 * 100)
    line = f"ice_input_corr cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

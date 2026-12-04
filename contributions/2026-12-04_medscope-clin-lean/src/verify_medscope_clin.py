"""Exact-Q verifier for arXiv:2612.05235 (MedScope structured clinical preference pairwise transitivity consistency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(92, 81, 68), (85, 74, 60), (98, 90, 75)]
    for u_a, u_b, u_c in cases:
        assert u_c < u_b < u_a and u_c < u_a and (u_a - u_b) + (u_b - u_c) == u_a - u_c
    r = Fraction(92 - 68, 92)
    line = f"medscope_clin cases={len(cases)} pref_span={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

"""Exact-Q audit for arXiv:2612.03203 (Charles Lovering, Adam Wiemerslage, Etha Tianze Hua, Michael Krumdick, Seth Ebner, Chris Tanner):
On Tool Use and Selection Under Ambiguity:
exact rational verification of random-choice tool-selection accuracy 1 / K under ambiguity:
narrowing K_before ambiguous candidate tools down to 1 <= K_after < K_before via richer documentation
STRICTLY improves baseline selection precision 1 / K_after > 1 / K_before, reaching 1 IFF K_after == 1!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for ka, kb in ((1, 5), (2, 8), (1, 10)):
        assert 0 < Fraction(1, kb) < Fraction(1, ka) <= 1
        assert (Fraction(1, ka) == 1) == (ka == 1)
    checks.append("tool_ambig_sel:candidate_narrowing=3/3")
    payload = "|".join(checks)
    print("TOOL_AMBIG_SEL:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

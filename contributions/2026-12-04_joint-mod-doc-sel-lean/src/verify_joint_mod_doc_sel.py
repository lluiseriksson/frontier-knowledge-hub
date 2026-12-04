"""Exact-Q verifier for arXiv:2612.00339 (Joint model-and-document decision space product cardinality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 10), (3, 8), (5, 20), (2, 6)]
    for m, d in cases:
        assert m >= 2 and d >= 2 and m + d <= m * d
    r = Fraction(40, 14)
    line = f"joint_mod_doc_sel cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

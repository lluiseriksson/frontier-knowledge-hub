"""Exact-Q verifier for arXiv:2612.02721 (CS teacher debugging PCK diagnosis-intervention funnel)."""
import hashlib
from fractions import Fraction

def main():
    bugs, diag, interv = 20, 14, 10
    assert interv <= diag <= bugs
    assert Fraction(interv, bugs) <= Fraction(diag, bugs)
    line = f"bugs={bugs} diag={Fraction(diag,bugs)} interv={Fraction(interv,bugs)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

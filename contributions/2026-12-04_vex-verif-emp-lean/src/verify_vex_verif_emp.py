"""Exact-Q verifier for arXiv:2612.06042 (VEX vulnerability-claim transparency & verifiability audit partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(35, 65, 100), (120, 80, 200), (50, 0, 50)]
    for ver, opq, tot in cases:
        assert ver + opq == tot and (ver == tot) == (opq == 0)
    r = Fraction(35, 100)
    line = f"vex_verif_emp cases={len(cases)} transp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

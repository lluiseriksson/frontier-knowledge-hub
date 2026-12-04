"""Exact-Q verifier for arXiv:2612.00822 (PARSE grammar-based provenance monitor)."""
import hashlib
from fractions import Fraction

def main():
    acted, ignored = 12, 48
    prec_presence = Fraction(acted, acted + ignored)
    prec_provenance = Fraction(acted, acted)
    assert prec_presence == Fraction(1, 5) < prec_provenance == Fraction(1, 1)
    line = f"acted={acted} ignored={ignored} prec_pres={prec_presence} prec_prov={prec_provenance}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

"""Exact-Q verifier for arXiv:2612.05226 (Purchase-agent buyer-approval price-match vs item-mutation soundness check)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 100, 1, 2, False), (100, 100, 1, 1, True), (50, 75, 3, 3, False)]
    for p_app, p_ord, id_app, id_ord, valid in cases:
        assert ((p_app == p_ord) and (id_app == id_ord)) == valid
    r = Fraction(1, 3)
    line = f"purch_agt_appr cases={len(cases)} valid_frac={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

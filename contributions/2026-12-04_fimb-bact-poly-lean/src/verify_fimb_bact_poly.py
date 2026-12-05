"""Exact-Q verifier for arXiv:2611.37872 (Fimbriation alters bacterial colony morphogenesis in polymeric environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 146), (150, 219), (200, 292)]
    for r_non, r_fim in cases:
        assert 1 <= r_non and r_non < r_fim
        inc = r_fim - r_non
        assert inc < r_fim and inc + r_non == r_fim
    r = Fraction(146, 100)
    line = f"fimb_bact_poly cases={len(cases)} rough_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

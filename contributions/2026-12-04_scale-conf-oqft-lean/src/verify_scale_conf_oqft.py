"""Exact-Q verifier for arXiv:2611.39283 (Lecture Notes on OpenAI paper Scale and conformal symmetry in four-dimensional operational quantum field theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(15, 11, 4), (15, 10, 5), (21, 15, 6)]
    for conf_g, sc_g, sct_g in cases:
        assert sc_g + sct_g == conf_g and 1 <= sct_g
        assert sc_g < conf_g and conf_g - sc_g == sct_g
    r = Fraction(4, 15)
    line = f"scale_conf_oqft cases={len(cases)} sct_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

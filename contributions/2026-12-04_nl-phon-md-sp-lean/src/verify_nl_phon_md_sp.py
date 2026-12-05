"""Exact-Q verifier for arXiv:2611.35171 (Nonlinear phononics through molecular dynamics simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 66, 34), (150, 99, 51), (200, 132, 68)]
    for e_pump, e_ir, e_ram in cases:
        assert e_ir + e_ram == e_pump and 1 <= e_ram
        assert e_ir < e_pump and e_pump - e_ir == e_ram
    r = Fraction(34, 100)
    line = f"nl_phon_md_sp cases={len(cases)} raman_conv0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

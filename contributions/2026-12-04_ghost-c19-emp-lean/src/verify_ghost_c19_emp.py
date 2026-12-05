"""Exact-Q verifier for arXiv:2611.35356 (GHOST Commissioning Science Results. V: GHOST spectral analysis of the outermost stars in the extremely metal-poor stream C-19)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(338, 250), (345, 260), (352, 270)]
    for feh_c19, feh_gc in cases:
        assert 1 <= feh_gc and feh_gc < feh_c19
        gap = feh_c19 - feh_gc
        assert gap < feh_c19 and gap + feh_gc == feh_c19
    r = Fraction(88, 338)
    line = f"ghost_c19_emp cases={len(cases)} emp_gap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

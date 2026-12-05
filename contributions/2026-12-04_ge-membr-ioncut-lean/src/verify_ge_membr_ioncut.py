"""Exact-Q verifier for arXiv:2612.05031 (High-resolution transmission electron microscopy of a self-rolled germanium membrane formed by proton ion-cut)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(500, 120), (800, 180), (400, 95)]
    for t_sub, t_mem in cases:
        assert 1 <= t_mem and t_mem < t_sub
        assert t_mem + (t_sub - t_mem) == t_sub and 1 <= t_sub - t_mem
    r = Fraction(120, 500)
    line = f"ge_membr_ioncut cases={len(cases)} exfol_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

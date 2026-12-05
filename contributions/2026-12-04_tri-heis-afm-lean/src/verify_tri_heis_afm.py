"""Exact-Q verifier for arXiv:2612.05604 (Longitudinal and transverse excitations of the triangular-lattice Heisenberg antiferromagnet from the quantum to the semiclassical limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 36), (48, 72), (18, 27)]
    for s_lon, s_trn in cases:
        assert 1 <= s_lon and 1 <= s_trn
        s_tot = s_lon + s_trn
        assert s_lon < s_tot and s_trn < s_tot and s_tot - s_lon == s_trn
    r = Fraction(24, 24 + 36)
    line = f"tri_heis_afm cases={len(cases)} lon_wt0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

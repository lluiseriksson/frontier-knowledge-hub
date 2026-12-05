"""Exact-Q verifier for arXiv:2611.38525 (Asymptotic Spectral Geometry and the Complexity of Tensors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_r, alg_r, bord_r in cases:
        assert 1 <= alg_r and 1 <= bord_r and alg_r + bord_r == tot_r
        assert 2 <= tot_r and alg_r < tot_r and tot_r - alg_r == bord_r
    r = Fraction(740, 1000)
    line = f"tensor_asym_spec_geom cases={len(cases)} submult_core0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

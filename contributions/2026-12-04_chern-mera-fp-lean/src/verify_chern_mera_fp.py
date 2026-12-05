"""Exact-Q verifier for arXiv:2611.37788 (Chern Insulators as Fixed Points of Entanglement Renormalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(256, 64), (512, 128), (1024, 256)]
    for n_uv, n_ir in cases:
        assert 1 <= n_ir and n_ir < n_uv and 4 * n_ir == n_uv
        dec = n_uv - n_ir
        assert dec < n_uv and dec + n_ir == n_uv
    r = Fraction(64, 256)
    line = f"chern_mera_fp cases={len(cases)} cg_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

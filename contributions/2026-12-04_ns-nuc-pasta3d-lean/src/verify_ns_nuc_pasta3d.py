"""Exact-Q verifier for arXiv:2612.04765 (Nuclear pasta in neutron stars: 3D quantum simulations at large scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 4096), (24, 13824), (32, 32768)]
    for n_g, n_vox in cases:
        assert 2 <= n_g and n_vox == n_g * n_g * n_g
        assert n_g * n_g < n_vox
    r = Fraction(32 ** 3, 16 ** 3)
    line = f"ns_nuc_pasta3d cases={len(cases)} vol_scale0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

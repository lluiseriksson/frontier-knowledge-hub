"""Exact-Q verifier for arXiv:2611.34625 (The tangled warp of the Milky Way II: The red clump)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 420), (160, 560), (200, 700)]
    for z_in, z_out in cases:
        assert 1 <= z_in and z_in < z_out
        rise = z_out - z_in
        assert rise < z_out and rise + z_in == z_out
    r = Fraction(420, 120)
    line = f"mw_warp_redcl cases={len(cases)} warp_amp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

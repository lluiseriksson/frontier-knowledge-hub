"""Exact-Q verifier for arXiv:2612.00166 (Cosmic distances from neutrino spectra cosmological redshift energy scaling)."""
import hashlib

def main():
    z, e_obs = 2, 150
    e_emit = (1 + z) * e_obs
    assert e_emit == 450 > e_obs
    line = f"z={z} e_obs={e_obs} e_emit={e_emit}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

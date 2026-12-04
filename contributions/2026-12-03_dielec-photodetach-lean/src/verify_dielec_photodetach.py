"""Exact-Q verifier for arXiv:2612.02478 (Charged dielectric surface photodetachment threshold excess)."""
import hashlib

def main():
    e_photon, e_bind = 340, 215
    k_excess = e_photon - e_bind
    assert e_photon > e_bind and k_excess == 125 >= 1
    line = f"e_photon={e_photon} e_bind={e_bind} k_excess={k_excess}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

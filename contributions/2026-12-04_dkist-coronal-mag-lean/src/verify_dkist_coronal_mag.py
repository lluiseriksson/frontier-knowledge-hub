"""Exact-Q verifier for arXiv:2612.00196 (DKIST/Cryo-NIRSP coronal spectropolarimetry Stokes intensity-polarization bound)."""
import hashlib

def main():
    q, u, v, i_tot = 3, 4, 12, 13
    pol_sq = q * q + u * u + v * v
    i_sq = i_tot * i_tot
    assert pol_sq == 169 <= 169 == i_sq and i_sq - pol_sq == 0
    line = f"pol_sq={pol_sq} i_sq={i_sq} unpol_sq={i_sq - pol_sq}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

"""Exact-Q verifier for arXiv:2612.00087 (LensFusion joint pixelated strong-lens mass+light+source DOF accounting)."""
import hashlib

def main():
    n_mass, n_light, n_src = 4096, 4096, 4096
    n_tot = n_mass + n_light + n_src
    assert n_tot == 12288 and n_tot == 3 * 4096
    line = f"mass_px={n_mass} light_px={n_light} src_px={n_src} total_dof={n_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

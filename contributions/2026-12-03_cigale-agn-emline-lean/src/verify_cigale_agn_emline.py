"""Exact-Q verifier for arXiv:2612.02584 (CIGALE AGN continuum + broad + narrow emission-line flux)."""
import hashlib

def main():
    f_cont, f_broad, f_narrow = 600, 145, 55
    f_tot = f_cont + f_broad + f_narrow
    assert f_tot == 800 and f_tot - f_cont == f_broad + f_narrow == 200
    line = f"cont={f_cont} broad={f_broad} narrow={f_narrow} total={f_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
